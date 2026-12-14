import requests  # 第三方库：用来发送 HTTP 请求（get / post 等）


class APIClient:
    """AIPClient：对被测系统接口的统一封装。

    凡是「获取验证码、登录」等接口，都通过这个类来调用。
    好处：URL、请求头等公共信息只写一次，测试代码更简洁。
    """

    # 被测系统的根地址（所有接口地址都从这里拼接）
    Base_url = 'http://kdtx-test.itheima.net'

    # 初始化方法（构造函数）
    def __init__(self):
        # 1) requests.Session()：创建一个「会话」。
        #    会话会自动保存 cookie、复用底层连接，比每次新建请求更高效。
        self.session = requests.Session()

        # 2) 公共请求头：告诉服务器「我是浏览器」「我发送的是 JSON 格式」。
        self.headers = {
            "User-Agent": "Mozilla/5.0(windows NT 10.0;Win64;x64) AppleWebKit/537.36",
            "Content-type": "application/json"
        }

    def get_captcha(self):
        """
  实例方法
  获取验证码。

        返回：response（requests 的响应对象）
        响应体里主要有两个字段：
          - uuid：本次验证码的唯一标识（登录时要一起提交）
          - img ：验证码图片（base64 编码，需要人眼识别出数字）
        """
        url = self.Base_url + '/api/captchaImage'  # 拼接完整接口地址
        response = self.session.get(url, headers=self.headers)  # 发送 GET 请求
        return response

    def login(self, username, password, code, uuid):
        """登录接口。

        参数：
          username : 用户名
          password : 密码
          code     : 验证码（图片里看到的数字）
          uuid     : 验证码唯一标识（来自 get_captcha）

        返回：response（登录结果，成功时 body 里会带 token）
        """
        url = self.Base_url + '/api/login'  # 拼接完整接口地址

        # 要提交给服务器的数据（字典的键名必须和接口文档一致）
        data = {
            "username": username,
            "password": password,
            "uuid": uuid,
            "code": code,
        }

        # 关键点：用 json= 而不是 data= 发送。
        #   json= 会把字典自动转成 JSON 字符串；误用 data= 会被当成表单提交，服务器无法解析。
        response = self.session.post(url, json=data, headers=self.headers)
        return response

    def close(self):
        """关闭会话，释放连接资源。"""
        self.session.close()