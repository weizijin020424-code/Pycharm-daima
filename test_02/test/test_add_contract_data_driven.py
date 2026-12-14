"""
合同管理 —— 新增合同 测试用例
============================
新增合同接口：POST /api/contract（需登录）
查询合同接口：GET /api/contract/list（需登录，可按手机号过滤）

流程：先创建课程（created_course_id 夹具已经建好一门课）→ 新增合同
     → 按手机号查询合同列表，验证合同确实新增成功。

说明：本用例的 fileName 直接写死一个文件地址，适合先单独验证「新增合同」接口；
      想走真实上传流程的，看 test_upload_contract_data_driven.py。
"""
import random
import time

import pytest

from src.contract_apiclient import ContractAPIClient


class TestAddContract:
    """新增合同 测试类。"""

    @pytest.fixture
    def contract_client(self, logged_in_client):
        """把已登录客户端换成「合同接口客户端」（共享同一个 session 和 token）。"""
        return ContractAPIClient.from_logged_in(logged_in_client)

    def test_add_contract(self, contract_client, created_course_id):
        """新增合同 + 查询验证。"""
        course_id = created_course_id  # 课程 id（合同必须挂在一门课上）

        # 1) 准备合同数据：编号和手机号带时间 / 随机数，保证多次运行不重复
        timestamp = int(time.time())
        contract_no = f"HT{timestamp}{random.randint(100, 999)}"
        phone = "138" + str(random.randint(10_000_000, 99_999_999))
        customer_name = "测试客户"

        print(f"\n合同编号={contract_no}，手机号={phone}，课程id={course_id}")

        # 2) 新增合同（文件地址写死）
        response = contract_client.add_contract(
            contract_no=contract_no,
            phone=phone,
            name=customer_name,
            subject="6",
            course_id=course_id,
            file_name="/profile/upload/test.png",
            channel="0",
        )
        print(f"====== 实际的请求URL: {response.request.url}")
        print(f"====== 实际发出的请求体: {response.request.body}")
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200, f"新增合同失败：{data.get('msg')}"
        print("    新增合同成功")

        # 3) 按手机号查询合同列表，验证新增成功
        list_response = contract_client.get_contract_list(phone=phone)
        print(f"====== 实际的请求URL: {list_response.request.url}")
        assert list_response.status_code == 200
        list_data = list_response.json()
        assert list_data["code"] == 200, f"查询合同失败：{list_data.get('msg')}"
        assert list_data["total"] > 0, "新增的合同没查到"

        # 在列表里找到刚新增的那条合同
        found = next((row for row in list_data["rows"] if row["contractNo"] == contract_no), None)
        assert found is not None, f"合同编号 {contract_no} 没在列表中"
        assert found["name"] == customer_name
        print(f"    验证通过：合同编号={found['contractNo']}，客户={found['name']}")
