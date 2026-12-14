import requests
import jsonpath
from lxml import etree

# 1. 静态 HTML 页面（巩固 lxml）
# 找一些简单的网站，比如** quotes.toscrape.com （一个专门用来练习爬虫的网站）**。
# 任务：爬取该网站的首页，提取出所有的名言内容、作者、标签。
# 要求：不许看教程，纯手写 XPath 或 lxml 代码。
# from lxml import etree
#
# url = "https://quotes.toscrape.com/"
# response = requests.get(url)
#
# html = etree.HTML(response.text)
#
# for quote in html.xpath('//div[@class="quote"]'):
#     text = quote.xpath('./span[@class="text"]/text()')[0]
#     author = quote.xpath('./span/small/text()')[0]
#     tags = quote.xpath('.//a[@class="tag"]/text()')
#
#     print("名言：", text)
#     print("作者：", author)
#     print("标签：", tags)


# 2. books.toscrape.com（图书网站）
# 地址：http://books.toscrape.com/
# 特点：商品列表 + 详情页，有分类
# 爬取目标：书名、价格、评分、库存
# 难度：⭐⭐
# 练到什么：列表页 → 详情页的二级爬取
# url = "http://books.toscrape.com/"
# response = requests.get(url, timeout=10)
# response.raise_for_status()
#
# html = etree.HTML(response.text)
#
# books = html.xpath('//article[@class="product_pod"]')
#
# for book in books:
#     name = book.xpath('.//h3/a/@title')[0]
#     price = book.xpath('.//p[@class="price_color"]/text()')[0]
#     rating = book.xpath('.//p[contains(@class, "star-rating")]/@class')[0]
#     rating = rating.split()[-1]
#     # 获取详情页链接
#     link = book.xpath('.//h3/a/@href')[0]
#     detail_url = url + link
#     # 获取详情页库存
#     detail = etree.HTML(requests.get(detail_url).text)
#     stock = detail.xpath('string(//p[@class="instock availability"])')
#     # 提取库存数字
#     stock = stock.split("(")[1].split()[0]
#
#     print("书名：", name)
#     print("价格：", price)
#     print("评分：", rating)
#     print("库存：", stock)


# 3. 豆瓣 Top250（经典入门）
# 地址：https://movie.douban.com/top250
# 特点：静态页面，但偶尔会弹验证码（练 User-Agent 伪装）
# 爬取目标：电影名、评分、评价人数、一句话简介
# 难度：⭐⭐
# 练到什么：请求头伪装、翻页、解析列表
# url = "https://movie.douban.com/top250"
# headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36"}
# response = requests.get(url, headers=headers, timeout=10)
# response.raise_for_status()
#
# html = etree.HTML(response.text)
#
# movies = html.xpath('//div[@class="item"]')
#
# for movie in movies:
#     name = movie.xpath('(.//span[@class="title"]/text())[1]')
#     score = movie.xpath('.//span[@class="rating_num"]/text()')
#     people = movie.xpath('.//div[@class="bd"]/div/span[last()]/text()')
#     intro = movie.xpath('.//div[@class="bd"]/p[2]/span/text()')
#     print(intro)
#     print("电影名：", name[0] if name else "暂无")
#     print("评分：", score[0] if score else "暂无")
#     print("评价人数：", people[0] if people else "暂无")
#     print("简介：", intro[0] if intro else "暂无")
#     print("-" * 30)


# 4. 公开 JSON API（巩固 JSONPath）
# 找一些不用登录的公开 API，比如** GitHub 公开仓库 API **。
# 任务：请求 https://api.github.com/repos/python/cpython，用 JSONPath 提取出仓库名 name、星标数 stargazers_count 和作者登录名 owner.login。
# 要求：必须用 jsonpath 模块，不要用 data['key'] 硬取。
url = "https://api.github.com/repos/python/cpython"
response = requests.get(url, timeout=10)
response.raise_for_status()

data = response.json()

name = jsonpath.jsonpath(data, '$.name')[0]
stars = jsonpath.jsonpath(data, '$.stargazers_count')[0]
owner = jsonpath.jsonpath(data, '$.owner.login')[0]

print("仓库名：", name)
print("星标数：", stars)
print("作者登录名：", owner)


# 5. 综合实战（静态 + 分页）
# 去爬一个新闻网站（比如新华网、环球网）的列表页。
# 任务：拿到新闻标题和链接，然后循环爬取前 5 页。
# 练习点：这一套下来，你会练到 Requests 的参数传递、lxml 解析、for 循环、防反爬加 time.sleep。
url = "https://world.huanqiu.com/"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36"}

for page in range(1, 6):
    print(f"\n=== 第 {page} 页 ===")

