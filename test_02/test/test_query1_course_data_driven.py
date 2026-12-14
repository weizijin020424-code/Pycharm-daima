from src.apiclient import APIClient


class TestQueryCourse:
    """查询课程 测试类。"""

    def test_query_course_by_id(self, logged_in_client, created_course):
        """正例：查询刚创建好的课程，详情字段必须和创建时一致。"""
        course = created_course  # 夹具里已经创建好课程
        response = logged_in_client.get_course_by_id(course["id"])

        # 1) HTTP 层
        assert response.status_code == 200

        # 2) 业务层
        data = response.json()
        assert data["code"] == 200, f"查询失败：{data.get('msg')}"
        assert data["msg"] == "操作成功"

        # 3) 数据层：详情字段必须和创建时一致
        detail = data["data"]
        assert detail["id"] == course["id"]
        assert detail["name"] == course["name"]
        assert detail["subject"] == course["subject"]
        assert detail["price"] == course["price"]
        assert detail["applicablePerson"] == course["applicable_person"]
        assert detail["info"] == course["info"]

    def test_query_course_not_exist(self, logged_in_client):
        """反例1：查询不存在的 id —— 实测 HTTP 200 + code 200，但没有 data。"""
        response = logged_in_client.get_course_by_id(999999999)
        assert response.status_code == 200
        assert response.json().get("data") is None

    def test_query_course_no_token(self):
        """反例2：未登录 —— HTTP 200，但响应体 code=401。"""
        anon_client = APIClient()  # 新客户端，没登录过
        response = anon_client.get_course_by_id(1)
        assert response.status_code == 200
        assert response.json()["code"] == 401
        assert "认证失败" in response.json()["msg"]
