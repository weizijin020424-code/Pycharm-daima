"""
正则表达式:指定特定规则，在文本中找到匹配该规则的文字
re.findall 返回的是第一个符合条件的文本
re.findall 找到所有符合规则的，打包成列表返回
re.match 从文章开头找，找不到直接返回None
re.sub

符号	含义				示例（匹配目标）
普通字符	匹配它本身			abc 只能匹配字符串中的 "abc"
.	匹配任意一个字符（除换行符外）	a.c 可以匹配 "abc"、"a1c"、"a#c"
\d	匹配任意一个数字（0-9）		\d\d 可以匹配 "12"，但不能匹配 "a1"
\w	匹配任意一个字母、数字或下划线	\w 可以匹配 "A"、"3"、"_"
\s	匹配任意一个空白字符（空格、Tab等）	a\sb 可以匹配 "a b"
[ ]	匹配方括号中任意一个字符		[abc] 可以匹配 "a"、"b" 或 "c"；[0-9] 等价于 \d
注意：\d、\w、\s 的大写形式（\D、\W、\S）表示反向匹配，即匹配“不是数字/单词/空白”的字符

符号	含义			示例
*	重复 0次或多次		a* 可以匹配 ""、"a"、"aa"
+	重复 1次或多次		a+ 可以匹配 "a"、"aa"，但不能匹配 ""
?	重复 0次或1次（即可选）	colou?r 可以匹配 "color" 和 "colour"
{n}	重复 恰好 n 次		\d{3} 匹配恰好3个数字，如 "123"
{n,}	重复 至少 n 次		\d{2,} 匹配2个或更多数字
{n,m}	重复 n 到 m 次		\d{2,4} 匹配2到4个数字

^ ：匹配字符串的开头（在多行模式中匹配行首）
$ ：匹配字符串的结尾（在多行模式中匹配行尾）
\b ：匹配单词的边界（即单词开头或结尾的位置）
示例：^Hello 只能匹配以 "Hello" 开头的字符串；world$ 只匹配以 "world" 结尾的。
"""
# import re
# text ="我的电话是 132345678.邮箱是 test_01@qq.com，13812345678"
# new_text = re.search(r'^1[3-9]\d{9}',text)
# if new_text:
#     print(new_text.group())
# else:
#     print(new_text)
# new_text = re.findall(r'1[3-9]\d{9}', text)
# print(new_text)
# email = re.search(r'\w+@\w+\.\w+', text)
# print(email.group())
# text = "请访问 https://www.example.com 或 http://test.com"
# urls = re.findall(r'https?://[\S]+', text)
# print(urls)
# result = re.match(r'1[3-9]\d{9}', text)
# print(result)
# text = "出生年月日是1999.02.17, 2004.07.06"
# new_text = re.sub(r'(\d{4})\.(\d{2})\.(\d{2})', r'\1年\2月\3日', text)
# print(new_text)


# import re
# text = """2025-01-15
# 2024-12-31
# 2023-06-07
# 2022-11-01
# 2021-03-09
# 2020-08-20
# 2019-05-16
# 1998-07-04
# 202-1-01
# 2025-1-15
# 2025-01-5
# 2025-01-155
# 2025/01/15"""
# # 查找所有以 202 开头的日期
# all_num = re.findall(r'^202\d[-/]\d{2}-\d+',text,re.M)
# print(all_num)