import pytest
from test_01.src.Apiclient import APIClient


class TestLogin:
    """登录接口测试类。WWxx

    注意：类名以 Test 开头，pytest 才会把它识别成测试类。
    """

    # 测试用到的「正确」账号密码（放成类属性，方便统一维护）
    VALID_USERNAME = 'admin'
    VALID_PASSWORD = 'HM_2023_test'

    # ==================== 夹具（fixture） ====================
    # fixture 用来「准备测试前需要的东西」，测试方法通过参数名来引用它。

    @pytest.fixture(scope='function')  # scope='function'：每个测试方法执行前都会重新运行一次
    def client(self):
        """夹具1：准备一个 AIPClient 客户端对象。

        yield 之前是「测试前的准备」，yield 之后是「测试后的清理」。
        """
        client = APIClient()  # 准备：创建客户端（内部会自动建立 Session）
        yield client          # 把 client 交给测试方法使用
        client.close()        # 清理：测试结束后关闭会话

    @pytest.fixture(scope='function')
    def captcha_info(self, client):
        """夹具2：获取一个「新鲜」的验证码 uuid。

        依赖 client 夹具（见参数），pytest 会先把 client 准备好再传进来。
        注意：验证码是一次性的，所以每个用例都要重新获取一个 uuid。
        """
        response = client.get_captcha()    # 调接口拿验证码
        assert response.status_code == 200  # 先确认接口调用成功
        data = response.json()              # 把响应体解析成字典
        return {"uuid": data["uuid"]}       # 只把 uuid 返回给用例

    # ==================== 测试用例 ====================
    # 约定：方法名以 test_ 开头，pytest 才会把它当成一条测试用例执行。

    def test_login_success(self, client: APIClient, captcha_info: dict):
        """用例（正向）：正确用户名 + 正确密码 + 正确验证码 → 登录成功。"""
        username = 'admin'
        password = 'HM_2023_test'

        uuid = captcha_info["uuid"]  # 从夹具拿到验证码唯一标识
        # 第 3 个参数 "2" 是验证码：当前测试环境的图片验证码固定为 2
        response = client.login(username, password, "2", uuid)

        # ---- 开始断言：检查结果是否符合预期 ----
        assert response.status_code == 200  # 1) HTTP 状态码是 200
        data = response.json()              #    把响应体解析成字典
        assert data["code"] == 200          # 2) 业务码是 200（业务成功）
        assert data["msg"] == "操作成功"     # 3) 提示信息是「操作成功」
        assert "token" in data              # 4) 返回里包含 token 字段
        assert data["token"] is not None and data["token"] != ""  # 5) token 不为空

        # 打印 token 前 20 个字符，方便肉眼确认
        print(f"登录成功，token:{data['token'][:20]}..")



    # ---- 异常用例 ----
    def test_login_fail_username_not_exist(self, client: APIClient, captcha_info: dict):
        """用例1（异常）：用户名不存在 → 登录失败。"""
        username = ''
        password = 'HM_2023_test'

        uuid = captcha_info["uuid"]
        response = client.login(username, password, "2", uuid)

        data = response.json()
        assert data["code"] != 200  # 业务码必定不等于 200
        assert "token" not in data  # 绝对不能返回 token


    def test_login_fail_username_and_password_not_exist(self, client: APIClient, captcha_info: dict):
        """用例2（异常）：用户名密码都不存在 → 登录失败。"""
        username = ''
        password = ''

        uuid = captcha_info["uuid"]
        response = client.login(username, password, "2", uuid)

        data = response.json()
        assert data["code"] != 200
        assert "token" not in data

    def test_login_fail_password_error(self, client: APIClient, captcha_info: dict):
        """用例3（异常）：密码不存在 → 登录失败。"""
        username = 'admin1'
        password = '34345'

        uuid = captcha_info["uuid"]
        response = client.login(username, password, "2", uuid)

        data = response.json()
        assert data["code"] != 200
        assert "token" not in data