"""
删除课程 测试用例（数据驱动）
============================
删除课程接口：DELETE /api/clues/course/:id

和「新增课程」「查询课程」「修改课程」一样，用数据驱动的方式：
  - 测试数据放在 data/course_data.py 的 DEL_COURSE_TEST_DATA
  - 本文件只写一份测试逻辑，pytest 的 @parametrize 自动把每条数据跑一遍

覆盖场景：
  ① 删除自己刚创建的课程 —— 成功，列表里查不到（详情里 isDelete=1）
  ② 对同一门课连续删两次 —— 逻辑删除，重复删也成功
  ③ 删除不存在的课程 id —— 失败（code=500）
  ④ 未登录直接删除 —— 认证失败（code=401）

注意：conftest.py 里的 created_course 夹具会先创建一门课，
      所以每条用例都有一门「自己的课」可以删；用例最后会统一清理。
"""
import pytest

from src.apiclient import APIClient
from data.course_data import DEL_COURSE_TEST_DATA


class TestCourseDel:
    """删除课程 测试类（数据驱动）"""

    @pytest.mark.parametrize("test_case", DEL_COURSE_TEST_DATA)
    def test_del_course_data_driven(self, logged_in_client, created_course, test_case):
        """删除课程用例。

        参数（都由 pytest 自动注入）：
          logged_in_client：conftest.py 里定义好的「已登录客户端」夹具
          created_course  ：conftest.py 里定义好的「创建课程并返回课程信息」夹具
          test_case       ：一条测试数据（一个字典）
        """
        # ---- 第 1 步：从测试数据里取字段 ----
        test_id = test_case["id"]               # 用例编号
        description = test_case["description"]  # 用例描述
        scenario = test_case["scenario"]        # 要走的场景
        experience = test_case["experience"]    # 期望结果（code / msg）

        course_id = created_course["id"]        # 夹具创建好的课程 id
        course_name = created_course["name"]    # 课程名称（后面查列表用）

        print(f"\n{'=' * 60}")
        print(f"执行测试用例：{test_id}-{description}")
        print(f"被测课程：id={course_id}，name={course_name}")

        try:
            # ============ 场景1：正常删除 ============
            if scenario == "delete_success":
                response = logged_in_client.delete_course(course_id)
                print(f"====== 实际的请求URL: {response.request.url}")

                # ---- HTTP 层断言 ----
                assert response.status_code == 200

                # ---- 业务层断言 ----
                data = response.json()
                print(f"响应数据：{data}")
                assert data["code"] == experience["code"], f"删除失败：{data.get('msg')}"
                assert data["msg"] == experience["msg"]

                # ---- 数据层断言1：列表里查不到这门课了 ----
                list_data = logged_in_client.get_course_list(name=course_name).json()
                print(f"删除后列表数据：{list_data}")
                assert list_data["code"] == 200
                assert all(row["id"] != course_id for row in list_data["rows"]), \
                    "删除后列表里还能查到该课程"

                # ---- 数据层断言2：详情还能查到，但 isDelete 变成 1（逻辑删除）----
                detail = logged_in_client.get_course_by_id(course_id).json()
                print(f"删除后详情数据：{detail}")
                assert detail["code"] == 200
                assert detail["data"]["isDelete"] == 1, "isDelete 应该变成 1"

            # ============ 场景2：重复删除 ============
            elif scenario == "delete_twice":
                first_response = logged_in_client.delete_course(course_id)
                print(f"第一次删除：{first_response.json()}")
                assert first_response.status_code == 200
                assert first_response.json()["code"] == experience["code"]

                second_response = logged_in_client.delete_course(course_id)
                print(f"第二次删除：{second_response.json()}")
                assert second_response.status_code == 200
                assert second_response.json()["code"] == experience["code"], \
                    "重复删除应该仍然成功（逻辑删除接口）"
                assert second_response.json()["msg"] == experience["msg"]

                # 重复删除后，列表里同样查不到
                list_data = logged_in_client.get_course_list(name=course_name).json()
                assert all(row["id"] != course_id for row in list_data["rows"]), \
                    "删除后列表里还能查到该课程"

            # ============ 场景3：删除不存在的课程 ============
            elif scenario == "delete_not_exist":
                response = logged_in_client.delete_course(999999999)
                print(f"====== 实际的请求URL: {response.request.url}")

                assert response.status_code == 200
                data = response.json()
                print(f"响应数据：{data}")
                assert data["code"] == experience["code"]
                assert data["msg"] == experience["msg"]

            # ============ 场景4：未登录删除 ============
            elif scenario == "delete_without_login":
                anonymous_client = APIClient()  # 新客户端，没有登录过，请求头里没有 token
                try:
                    response = anonymous_client.delete_course(course_id)
                    print(f"====== 实际的请求URL: {response.request.url}")
                finally:
                    anonymous_client.close()  # 用完关闭会话

                assert response.status_code == 200
                data = response.json()
                print(f"响应数据：{data}")
                assert data["code"] == experience["code"]
                assert experience["msg_contains"] in data["msg"]

                # 未登录删除失败后，课程应该还在（isDelete=0）
                detail = logged_in_client.get_course_by_id(course_id).json()
                assert detail["data"]["isDelete"] == 0, "未登录删除不应该真的删掉课程"

            else:
                pytest.fail(f"未知场景：{scenario}")

            print(f"✅ 用例 {test_id} 通过!")

        finally:
            # ---- 清理：把夹具创建的课程删掉 ----
            # 接口是逻辑删除，重复删除也会返回成功，所以这里放心再删一次；
            # 场景1、2 已经删过，场景3、4 还没删，这一行统一兜底。
            logged_in_client.delete_course(course_id)
