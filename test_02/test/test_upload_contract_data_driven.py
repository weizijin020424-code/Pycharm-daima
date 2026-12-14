"""
合同管理 —— 上传合同文件 + 新增合同 测试用例
==========================================
文件上传接口：POST /api/common/upload（multipart/form-data，字段名 file）
新增合同接口：POST /api/contract（需登录）
查询合同接口：GET /api/contract/list（需登录，可按手机号过滤）

流程：先创建课程 → 上传一个临时 png 文件，拿到服务器返回的 fileName
     → 用这个 fileName 新增合同 → 按手机号查询合同列表验证 → 删除临时文件。

和 test_add_contract_data_driven.py 的区别：
  那个用例的 fileName 是写死的；本用例走真实上传流程，
  用上传接口返回的 fileName 新增合同，更贴近真实业务。
"""
import base64
import os
import random
import tempfile
import time

import pytest

from src.contract_apiclient import ContractAPIClient

# 1×1 的 PNG 图片（base64），用来模拟真实的合同文件
TINY_PNG_BASE64 = (
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+ip1sAAAAASUVORK5CYII="
)


class TestUploadContract:
    """上传合同文件 + 新增合同 测试类。"""

    @pytest.fixture
    def contract_client(self, logged_in_client):
        """把已登录客户端换成「合同接口客户端」（共享同一个 session 和 token）。"""
        return ContractAPIClient.from_logged_in(logged_in_client)

    def test_upload_and_add_contract(self, contract_client, created_course_id):
        """上传合同文件 → 新增合同 → 查询验证。"""
        course_id = created_course_id  # 课程 id（合同必须挂在一门课上）

        # 1) 准备合同数据：编号和手机号带时间 / 随机数，保证多次运行不重复
        timestamp = int(time.time())
        contract_no = f"HT{timestamp}{random.randint(100, 999)}"
        phone = "138" + str(random.randint(10_000_000, 99_999_999))
        customer_name = "测试客户"

        temp_file_path = None  # 临时文件路径，最后要删掉
        try:
            # 2) 生成一个临时 png 文件，模拟用户选择合同文件
            with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as temp_file:
                temp_file.write(base64.b64decode(TINY_PNG_BASE64))
                temp_file_path = temp_file.name
            print(f"\n临时文件：{temp_file_path}")

            # 3) 上传文件，拿到服务器返回的真实文件地址 fileName
            upload_response = contract_client.upload_file(temp_file_path)
            print(f"====== 实际的请求URL: {upload_response.request.url}")
            assert upload_response.status_code == 200
            upload_data = upload_response.json()
            assert upload_data["code"] == 200, f"上传失败：{upload_data.get('msg')}"
            file_name = upload_data["fileName"]
            print(f"    上传成功，fileName={file_name}")
            assert file_name.startswith("/profile/upload/"), f"fileName 格式不对：{file_name}"

            # 4) 用上传返回的 fileName 新增合同
            response = contract_client.add_contract(
                contract_no=contract_no,
                phone=phone,
                name=customer_name,
                subject="6",
                course_id=course_id,
                file_name=file_name,
                channel="0",
            )
            print(f"====== 实际发出的请求体: {response.request.body}")
            assert response.status_code == 200
            data = response.json()
            assert data["code"] == 200, f"新增合同失败：{data.get('msg')}"
            print("    新增合同成功")

            # 5) 按手机号查询合同列表，验证新增成功且文件地址正确
            list_response = contract_client.get_contract_list(phone=phone)
            print(f"====== 实际的请求URL: {list_response.request.url}")
            assert list_response.status_code == 200
            list_data = list_response.json()
            assert list_data["code"] == 200, f"查询合同失败：{list_data.get('msg')}"
            assert list_data["total"] > 0, "新增的合同没查到"

            found = next((row for row in list_data["rows"] if row["contractNo"] == contract_no), None)
            assert found is not None, f"合同编号 {contract_no} 没在列表中"
            assert found["name"] == customer_name
            assert found["fileName"] == file_name, "合同里的 fileName 和上传返回的不一致"
            print(f"    验证通过：合同编号={found['contractNo']}，客户={found['name']}，文件={found['fileName']}")
        finally:
            # 6) 清理临时文件
            if temp_file_path and os.path.exists(temp_file_path):
                os.remove(temp_file_path)
