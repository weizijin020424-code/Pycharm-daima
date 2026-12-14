import pytest

from data.course_data import QUERY_COURSE_TEST_DATA


class TestCourseQuery:
    """查询课程 测试类（数据驱动）"""
    # @pytest.mark.parametrize：参数化，把 QUERY_COURSE_TEST_DATA 里每条数据喂给 test_case
    @pytest.mark.parametrize("test_case", QUERY_COURSE_TEST_DATA)
    def test_query_course_data_driven(self, logged_in_client, test_case):
        # ---- 第 1 步：从测试数据里取字段 ----
        test_id = test_case["id"]               # 用例编号
        description = test_case["description"]  # 用例描述
        params = test_case["params"]            # 查询条件（字典）
        experience = test_case["experience"]    # 期望结果（code / msg / has_data）

        print(f"\n{'=' * 60}")
        print(f"执行测试用例：{test_id}-{description}")
        print(f"查询参数：{params}")

        # ---- 第 2 步：发送查询请求 ----
        # 查询接口用 GET，条件用 params 拼在 URL 后面（不是放 body）
        response = logged_in_client.get_course_list(**params)
        print(f"====== 实际的请求URL: {response.request.url}")

        # ---- 第 3 步：HTTP 层断言 ----
        assert response.status_code == 200

        # ---- 第 4 步：业务层断言 ----
        data = response.json()
        print(f"响应数据：{data}")
        assert data["code"] == experience["code"]
        if "msg" in experience:  # 期望里写了 msg 才校验
            assert data["msg"] == experience["msg"]

        # ---- 第 5 步：数据层断言 ----
        # 列表接口返回 {"total":N, "rows":[...], "code":200, "msg":"查询成功"}
        if experience.get("has_data"):
            assert data["total"] > 0, f"期望查到数据，实际 total={data['total']}"
            assert len(data["rows"]) > 0, "rows 不能为空"
        else:
            assert data["total"] == 0, f"期望查不到数据，实际 total={data['total']}"
            assert data["rows"] == [], f"rows 应该为空，实际 {data['rows']}"

        print(f"✅ 用例 {test_id} 通过!")
