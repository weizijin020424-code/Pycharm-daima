import pytest
from src.apiclient import APIClient
# from data.login_data import LOGIN_TEST_DATA_JSON
import configparser
import os
import yaml

# 1. 计算项目根目录（为了准确找到文件路径）
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 2. 在文件最外层，直接读取 config.ini 拿真实密码
config = configparser.ConfigParser()
config.read(os.path.join(ROOT_DIR, "config", "config.ini"), encoding="utf-8")
real_password = config.get("login", "password")

# 3. 在文件最外层，直接读取 YAML 数据
yaml_path = os.path.join(ROOT_DIR, "data", "login_data.yaml")
with open(yaml_path, "r", encoding="utf-8") as f:
    yaml_data = yaml.safe_load(f)

# 4. 拿到 YAML 里的列表，并直接把占位符替换掉
LOGIN_TEST_DATA = yaml_data["login_test_data"]
for case in LOGIN_TEST_DATA:
    # 注意看你的 YAML 里占位符有没有空格，我假设是 ${PASSWORD}
    if case.get("password") == "${PASSWORD}":
        case["password"] = real_password

class TestLoginDataDriven:
    CORRECT_CAPTCHA = "2"

    # ==================== 夹具（fixture） ====================
    # fixture 用来「准备测试前需要的东西」，测试方法通过参数名来引用它。
    @pytest.fixture(scope="function")
    # scope="function"：每个测试方法执行前，都会重新运行一次这个夹具
    def login_client(self):
        """夹具1：准备一个「登录客户端」对象。

               yield 之前的代码是「测试前准备」，yield 之后是「测试后清理」。
               """
        login_client = APIClient()  # 准备：创建客户端（内部会自动建立 Session 会话）
        # Session 能让你的多个请求"记住"彼此之间的状态，尤其是登录状态
        yield login_client  # 把客户端交给测试方法使用
        login_client.close()  # 清理：测试结束后关闭会话，释放连接资源

    @pytest.fixture(scope="function")
    def captcha_client(self, login_client):
        """夹具2：获取一个「新鲜」的验证码 uuid。

        注意：
          1) 依赖 login_client 夹具（见函数参数），pytest 会先把 login_client 准备好再传进来。
          2) 验证码是一次性的，每跑一条用例都要重新获取一个 uuid，所以也是 function 级别。
        """
        response = login_client.get_captcha()  # 调用接口拿验证码
        assert response.status_code == 200  # 先确认接口调用成功（HTTP 状态码 200）
        data = response.json()  # 把响应体（JSON 字符串）解析成字典
        return {"uuid": data["uuid"]}  # 只把 uuid 返回给用例使用

    @pytest.mark.parametrize("test_case",LOGIN_TEST_DATA)  # 注入被测数据，把 LOGIN_TEST_DATA_JSON 这个列表里的“每一个元素（字典）”，依次传给 test_case
    def test_login_data_driven(self, login_client, captcha_client, test_case):
        """核心用例：一份代码，跑完数据文件里的所有场景。
                参数说明（都由 pytest 自动注入，不需要手动传）：
                    login_client  ：夹具1 提供的客户端对象
                    captcha_client：夹具2 提供的验证码信息（含 uuid）
                    test_case     ：parametrize 注入的「一条测试数据」（一个字典）
        """
        # ---- 第 1 步：从测试数据里取字段 ----
        test_id = test_case["id"]                    # 用例编号，如 TC_LOGIN_001
        description = test_case["description"]       # 用例描述
        username = test_case["username"]             # 用户名
        password = test_case["password"]             # 密码
        code_type = test_case["code_type"]           # 验证码类型："correct" / "wrong"
        expected_code = test_case["expected_code"]   # 期望的业务码：200=成功 / 500=失败
        # expected_msg 用 get() 而不是 []，因为有些用例可能没写这个字段，用 get 不会报错（返回 None）
        expected_msg = test_case.get("expected_msg")
        # check_token 同理用 get()，并给默认值 False（不校验 token）
        check_token = test_case.get("check_token", False)

        # ---- 第 2 步：准备「真实」的请求参数 ----
        # code_type 只是一个标记（"correct"/"wrong"），要转成真正的验证码：
        #   标记为 correct → 用正确验证码 CORRECT_CAPTCHA（即 "2"）
        #   否则（wrong） → 用错误验证码 "9999"
        code = self.CORRECT_CAPTCHA if code_type == "correct" else "9999"

        # uuid 不在测试数据里，而是来自验证码夹具（每个用例重新获取一个）
        uuid = captcha_client["uuid"]

        # ---- 第 3 步：执行 ----
        print(f"\n执行用例：{test_id} - {description}")  # 打印当前执行哪条用例，方便观察
        # 用「关键字参数」调用 login，好处是名字清晰、参数顺序可以随意调换
        response = login_client.login(
            username=username,
            password=password,
            uuid=uuid,
            code=code,
        )

        # ---- 第 4 步：断言（校验结果是否符合预期）----
        assert response.status_code == 200  # 1) HTTP 状态码必须是 200
        data = response.json()              #    把响应体解析成字典

        # 2) 业务码要和期望一致。
        #    行尾的反斜杠 \ 表示「这行还没写完，换行继续」，让长语句读起来更清楚。
        assert data["code"] == expected_code, \
            f"用例{test_id}失败：期望 code={expected_code}，实际 code={data['code']}"

        # 3) 如果数据里写了期望提示信息，就校验提示信息；没写则跳过（比如有些用例不关心 msg）
        if expected_msg:
            assert data["msg"] == expected_msg, \
                f"用例{test_id}失败：期望 msg={expected_msg}，实际 msg={data['msg']}"

        # 4) 只有成功用例才校验 token（失败用例的返回里根本没有 token）
        if check_token:
            assert "token" in data                          # token 字段必须存在
            assert data["token"] is not None and data["token"] != ""  # token 不能为空
            print(f"token:{data['token'][:30]}...")         # 打印 token 前 30 个字符

        print(f"用例{test_id}通过！")