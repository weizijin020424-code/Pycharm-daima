# 练习题
data = {
    "code": 0,
    "msg": "success",
    "data": {
        "total": 4,
        "list": [
            {
                "id": 1,
                "name": "苹果手机",
                "price": 5999,
                "tags": ["热卖", "旗舰"],
                "seller": {
                    "name": "苹果官方",
                    "city": "北京"
                }
            },
            {
                "id": 2,
                "name": "华为手机",
                "price": 4999,
                "tags": ["新品", "5G"],
                "seller": {
                    "name": "华为官方",
                    "city": "深圳"
                }
            },
            {
                "id": 3,
                "name": "小米手机",
                "price": 3999,
                "tags": ["热卖", "性价比"],
                "seller": {
                    "name": "小米官方",
                    "city": "北京"
                }
            },
            {
                "id": 4,
                "name": "OPPO手机",
                "price": 2999,
                "tags": ["拍照"],
                "seller": {
                    "name": "OPPO官方",
                    "city": "东莞"
                }
            }
        ]
    }
}

# 题目： 提取所有商品的 name。
from jsonpath import jsonpath
name = jsonpath(data, '$.data.list[*].name')
print(name)

# 题目： 提取 price 大于 4000 的商品名称
from jsonpath import jsonpath
name = jsonpath(data, '$.data.list[?(@.price > 4000)].name')
print(name)

# 题目： 提取所有层级中叫 name 的字段（注意：商品名和卖家名都叫 name）
from jsonpath import jsonpath
name = jsonpath(data, '$..name')
print(name)



