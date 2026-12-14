"""
Field:
控制年龄范围: 大于等于 小于等于 ge le  大于 小于 gt lt
控制字符串长度: min_length  max_length
必填: ...
默认值: default
正则表达式: pattern
介绍: description
去除敏感信息: exclude 在序列化的时候隐藏
自定义: field_validator, model_validator
序列化: model_dump  model_dump_json
"""

# from pydantic import BaseModel
#
# class User(BaseModel):
#     name: str
#     age: int
#     adult: bool
#
# try:
#     User(name='小明', age='20', adult=True)
# except Exception as e:
#     print(e)
#
# def user_message(name, age, adult):
#     return {'姓名': name, '年龄': age, '成年': adult}



# from pydantic import Field，field_validator
#
# class User(BaseModel):
#     name:str= Field(..., min_length=1, max_length=20, description='用户姓名')
#     age:int=Field(..., gt=17, lt=20, description='用户年龄')
#     adult:bool=Field(default=True)
#     phone:str = Field(..., pattern='1[3-9]\d{9}')

# u = User(name='小明', age=18, phone='13800001111')
# print(u.name)
# print(u.age)
# print(u.adult)


# class Registr(BaseModel):
#     username: str
#     password: str
#
#     @field_validator('password')
#     @classmethod
#     def check_password(cls, v, info):
#         if v == info.data.get('username'):
#             raise ValueError('密码不能和用户名相同')
#         return v
#
# Registr(username='admin', password='123456')


# 输入商品名和价格  要求  价格不能小于0   用自定义的方法实现
from pydantic import BaseModel, Field, field_validator,model_validator

# class Product(BaseModel):
#     name: str
#     price: float = Field(ge=0)
#
#     @field_validator("price")
#     @classmethod
#     def check_price(cls, value):
#         if value < 0:
#             raise ValueError("商品价格不能小于 0")
#         return value
#
# try:
#     product = Product(name="苹果", price=5)
#     print(product)
#
# except ValueError as e:
#     print("校验失败：", e)



# 简介写法
class User(BaseModel):
    password: str
    cof_password: str

    # mode参数: before/after  类型转换之前/类型转换之后
    @model_validator(mode='after')
    def check_cof_password(self):
        if self.password != self.cof_password:
            raise ValueError('两次输入的密码必须相等')
        return self

print(User(password='1234567', cof_password='1234567'))



