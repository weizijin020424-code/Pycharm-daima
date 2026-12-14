# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html
import scrapy

# 定义一个继承自 scrapy.Item 的类。scrapy.Item 类似一个受约束的字典，专门用来装爬虫抓到的结构化数据
class DoubanMovieItem(scrapy.Item):
    title = scrapy.Field()
    director = scrapy.Field()
    actor = scrapy.Field()
    year = scrapy.Field()
    movie_type = scrapy.Field()


