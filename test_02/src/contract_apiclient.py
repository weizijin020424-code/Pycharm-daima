import mimetypes  # 按文件名猜 MIME 类型（上传文件时用）
import os

from src.apiclient import APIClient


class ContractAPIClient(APIClient):
    """合同接口客户端：继承 APIClient，复用它的 session、请求头和登录态。"""

    @classmethod
    def from_logged_in(cls, client):
        """用「已登录的 APIClient」生成合同客户端，共享同一个 session 和 token。"""
        contract_client = cls()
        contract_client.session = client.session
        contract_client.headers = client.headers
        contract_client.token = getattr(client, "token", None)
        return contract_client

    def add_contract(self, contract_no, phone, name, subject, course_id, file_name, channel="0"):
        """新增合同（需先登录）。接口：POST /api/contract。

        参数：
          contract_no : 合同编号（必填）
          phone       : 客户手机号（必填）
          name        : 客户姓名（必填）
          subject     : 意向学科（必填）
          course_id   : 课程 id（必填，合同要挂在一门课上）
          file_name   : 合同文件地址（必填，可以是写死的路径，也可以是上传接口返回的 fileName）
          channel     : 渠道来源（0：线上活动，1：推广介绍）
        """
        url = self.Base_url + "/api/contract"
        data = {
            "contractNo": contract_no,
            "phone": phone,
            "name": name,
            "subject": subject,
            "courseId": course_id,
            "fileName": file_name,
            "channel": channel,
        }
        response = self.session.post(url, json=data, headers=self.headers, timeout=10)
        return response

    def get_contract_list(self, phone=""):
        """查询合同列表（需先登录）。接口：GET /api/contract/list。

        参数：
          phone : 客户手机号（可选，传了就按手机号过滤，不传查全部）
        """
        url = self.Base_url + "/api/contract/list"
        params = {}
        if phone:
            params["phone"] = phone
        response = self.session.get(url, params=params, headers=self.headers, timeout=10)
        return response

    def upload_file(self, file_path):
        """上传合同文件（需先登录）。接口：POST /api/common/upload。

        注意：上传接口是 multipart/form-data，不能带 application/json 的 Content-Type，
        这里单独构造请求头，让 requests 自己生成带 boundary 的 multipart 头。
        """
        url = self.Base_url + "/api/common/upload"
        # 按扩展名猜 MIME 类型，猜不到就用通用二进制类型
        mime_type = mimetypes.guess_type(file_path)[0] or "application/octet-stream"
        headers = {
            "User-Agent": self.headers.get("User-Agent", ""),
            "Authorization": self.headers.get("Authorization", ""),
        }
        with open(file_path, "rb") as file_obj:
            files = {"file": (os.path.basename(file_path), file_obj, mime_type)}
            response = self.session.post(url, files=files, headers=headers, timeout=10)
        return response
