import requests  # 第三方库：用来发送 HTTP 请求（get / post / put 等）


class APIClient:
    # 被测系统的根地址（所有接口地址都从这里拼接）
    # 注意：用 http 访问时，服务器会把 PUT 请求 301 重定向到 https，
    #       而 requests 跟随重定向时会把 PUT 改成 GET、丢掉请求体，
    #       修改课程接口就会报「Required request body is missing」。
    #       所以这里统一使用 https。
    Base_url = 'https://kdtx-test.itheima.net'

    # 初始化方法（构造函数）
    def __init__(self):
        # 1) requests.Session()：创建一个「会话」。
        #    会话会自动保存 cookie、复用底层连接，比每次新建请求更高效。
        self.session = requests.Session()

        # 2) 公共请求头：告诉服务器「我是浏览器」「我发送的是 JSON 格式」。
        self.headers = {
            "User-Agent": "Mozilla/5.0(windows NT 10.0;Win64;x64) AppleWebKit/537.36",
            "Content-Type": "application/json"
        }

    def get_captcha(self):
        url = self.Base_url + '/api/captchaImage'  # 拼接完整接口地址
        response = self.session.get(url, headers=self.headers)  # 发送 GET 请求
        return response

    def login(self, username, password, code, uuid):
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

    def set_token(self, token):
        """登录成功后，把 token 存起来，并放进请求头。

        后续所有需要登录的接口，请求头都会自动带上：
            Authorization: Bearer <token>
        服务器看到这个头，才知道「你是谁」。
        """
        self.token = token  # 存 token
        self.headers["Authorization"] = f"Bearer {self.token}"  # 放进请求头

    # ==================== 课程管理接口 ====================

    def add_course(self, name, subject, price, applicable_person, info=""):
        """新增课程（需先登录）。

        参数：
          name             : 课程名称
          subject          : 学科
          price            : 价格
          applicable_person: 适用人群
          info             : 课程介绍（可选，默认空字符串）
        """
        url = self.Base_url + '/api/clues/course'  # 新增课程的接口地址
        data = {
            "name": name,
            "subject": subject,
            "price": price,
            # 注意：接口文档里的字段名是驼峰 applicablePerson，不是 applicable_person。
            #       写成 applicable_person 不会报错，但服务器会静默忽略这个字段。
            "applicablePerson": applicable_person,
            "info": info,
        }
        response = self.session.post(url, json=data, headers=self.headers)
        return response

    def get_course_list(self, name="", subject="", price="", applicable_person="", info=""):
        """查询课程列表（需先登录）。

        所有参数都是可选的：传了就按条件过滤，不传就查全部。
        """
        url = self.Base_url + '/api/clues/course/list'  # 查询列表的接口地址

        # 查询接口用 GET，参数用 params 拼在 URL 后面（而不是像新增那样放 body）
        params = {}
        if name:  # 传了名字，就按名字过滤
            params["name"] = name
        if subject:
            params["subject"] = subject
        # 默认值是空字符串，这里要同时排除 None 和 ""，否则会带一个空 price 参数给服务器
        if price not in (None, ""):
            params["price"] = price
        if applicable_person:
            params["applicablePerson"] = applicable_person  # 查询参数同样是驼峰
        if info:
            params["info"] = info

        response = self.session.get(url, params=params, headers=self.headers)
        return response

    def update_course(self, course_id, name="", subject="", price=None, applicable_person="", info=""):
        """修改课程（需先登录），接口：PUT /api/clues/course。

        参数：
          course_id        : 课程 ID（必填）
          name             : 课程名称
          subject          : 学科
          price            : 价格
          applicable_person: 适用人群
          info             : 课程介绍
        """
        url = self.Base_url + '/api/clues/course'
        data = {
            "id": course_id,
            "name": name,
            "subject": subject,
            "price": price,
            "applicablePerson": applicable_person,  # 字段名是驼峰，理由同新增课程
            "info": info,
        }
        response = self.session.put(url, json=data, headers=self.headers)
        return response

    def get_course_by_id(self, course_id):
        """按 ID 查询课程详情（需先登录）。"""
        url = self.Base_url + f"/api/clues/course/{course_id}"
        response = self.session.get(url, headers=self.headers)
        return response

    def delete_course(self, course_id):
        """删除课程（需先登录），接口：DELETE /api/clues/course/:id。

        注意：这个接口是「逻辑删除」——
              删除成功后按 id 查详情仍然能查到，只是 isDelete 变成 1；
              查询课程列表时则不会再显示这门课。
        """
        url = self.Base_url + f"/api/clues/course/{course_id}"
        response = self.session.delete(url, headers=self.headers)
        return response

    def close(self):
        """关闭会话，释放连接资源。"""
        self.session.close()