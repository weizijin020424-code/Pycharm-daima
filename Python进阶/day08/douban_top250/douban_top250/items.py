# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class DoubanMovieItem(scrapy.Item):
    """豆瓣 Top250 电影数据结构"""
    title = scrapy.Field()       # 电影名称
    director = scrapy.Field()    # 导演
    actor = scrapy.Field()       # 主演
    year = scrapy.Field()        # 播出年份
    movie_type = scrapy.Field()  # 电影类型