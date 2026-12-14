"""课程管理接口的测试数据。"""

import time

# ================== 新增课程测试数据 ==================
ADD_COURSE_TEST_DATA = [
    {
        "id": "TEST_COURSE_ADD_001",
        "description": "正常添加课程--成功",
        "course": {
            "name": f"自动化测试实战课1{int(time.time())}",
            "subject": "6",
            "price": 888,
            "applicableperson": "2",
            "info": "从零开始学自动化测试",
        },
        "experience": {
            "code": 200,
            "msg": "操作成功",
        },
        "check_exists": True,  # 验证课程是否存在
    }
]

# ================== 查询课程列表测试数据 ==================
# 说明：params 里的 key 必须和 APIClient.get_course_list() 的形参名一致：
#       name、subject、price、applicable_person、info
QUERY_COURSE_TEST_DATA = [
    {
        "id": "TEST_COURSE_QUERY_001",
        "description": "查询所有课程--成功（不传任何参数）",
        "params": {},
        "experience": {
            "code": 200,
            "msg": "查询成功",
            "has_data": True,
        },
    },
    {
        "id": "TEST_COURSE_QUERY_002",
        "description": "按课程名称查询--成功",
        "params": {
            "name": "自动化测试实战课",
        },
        "experience": {
            "code": 200,
            "msg": "查询成功",
            "has_data": True,
        },
    },
    {
        "id": "TEST_COURSE_QUERY_003",
        "description": "按不存在的课程名称查询--无数据",
        "params": {
            "name": "不存在的课程_xyz_888",
        },
        "experience": {
            "code": 200,
            "msg": "查询成功",
            "has_data": False,
        },
    },
]

# ================== 删除课程测试数据 ==================
# 说明：scenario 表示这条数据要走的场景，测试方法里按场景分支：
#       delete_success      ：删除自己刚创建的课程（正常删除）
#       delete_twice        ：对同一门课连续删两次（接口是逻辑删除，重复删也成功）
#       delete_not_exist    ：删除一个不存在的课程 id（预期失败）
#       delete_without_login：不登录直接删除（预期认证失败）
DEL_COURSE_TEST_DATA = [
    {
        "id": "TEST_COURSE_DEL_001",
        "description": "删除自己创建的课程--成功，列表里查不到",
        "scenario": "delete_success",
        "experience": {
            "code": 200,
            "msg": "操作成功",
        },
    },
    {
        "id": "TEST_COURSE_DEL_002",
        "description": "重复删除同一门课程--仍然成功",
        "scenario": "delete_twice",
        "experience": {
            "code": 200,
            "msg": "操作成功",
        },
    },
    {
        "id": "TEST_COURSE_DEL_003",
        "description": "删除不存在的课程--失败",
        "scenario": "delete_not_exist",
        "experience": {
            "code": 500,
            "msg": "操作失败",
        },
    },
    {
        "id": "TEST_COURSE_DEL_004",
        "description": "未登录删除课程--认证失败",
        "scenario": "delete_without_login",
        "experience": {
            "code": 401,
            "msg_contains": "认证失败",
        },
    },
]
