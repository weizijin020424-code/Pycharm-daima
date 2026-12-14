"""
表达式	含义			示例
$	根节点			$ 表示整个 JSON
.	子节点			$.data
..	递归搜索（任意层级）	$..name 找所有 name
*	通配符			$.data.list[*] 所有元素
[0]	索引			$.data.list[0]
[0:2]	切片			$.data.list[0:2]
[?()]	过滤表达式		$..list[?(@.id==1)]
重要提醒：jsonpath() 永远返回列表
"""

# import requests
# from jsonpath import jsonpath
# from lxml import etree
#
# response = requests.get('https://api.github.com/repos/python/cpython')
# data = response.json()
#
# name = jsonpath(data, '$..name')
# print(name)
# url = jsonpath(data,'$.owner.url')
# print(url)
# all = jsonpath(data,'$.owner.*')
# print(all)
# ids = jsonpath(all,'$.owner[*]')
# print(ids)

"""
XPath 表达式	 	含义
.			当前节点
/			从根节点取子节点
//			从任意位置取节点
@			取属性
text()			取文本内容
*			通配符
[n]			第 n 个元素（从1开始）
[last()]			最后一个
[position()<3]		前两个
[@class="xxx"]		属性等于 xxx
[contains(@class,"xxx")]	属性包含 xxx
返回类型均为列表
"""
from lxml import etree
import requests

response = requests.get('https://quotes.toscrape.com/')
data = etree.HTML(response.text)

quotes = data.xpath('.//div[@class="quote"]')
for quote in quotes:
    text = quote.xpath('./span[@class="text"]/text()')
    author = quote.xpath('.//small[@class="author"]/text()')
    text = text[0] if text else None
    author = author[0] if author else None
    print(f"名言{text}--作者{author}")