# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
import csv
import os

class DoubanTop250Pipeline:
    """清洗 + 去重 + 写入 CSV"""

    def open_spider(self, spider):
        # utf-8-sig 让 Excel 打开不乱码
        self.file = open('douban_movies.csv', 'w', newline='', encoding='utf-8-sig')
        self.writer = csv.DictWriter(
            self.file,
            fieldnames=['title', 'director', 'actor', 'year', 'movie_type']
        )
        self.writer.writeheader()
        self.seen = set()  # 去重集合，存 (title, year) 组合

    def process_item(self, item, spider):
        # 1. 清洗：去掉字符串两端的空白和 \xa0
        for key in item.fields:
            value = item.get(key)
            if isinstance(value, str):
                item[key] = value.replace('\xa0', ' ').strip()

        # 2. 去重：以「电影名 + 年份」作为唯一标识
        unique_key = (item.get('title'), item.get('year'))
        if unique_key in self.seen:
            spider.logger.info(f"重复数据，已跳过: {unique_key}")
            return item
        self.seen.add(unique_key)

        # 3. 写入 CSV
        self.writer.writerow(dict(item))
        spider.logger.info(f"已保存: {item.get('title')} ({item.get('year')})")

        return item

    def close_spider(self, spider):
        self.file.close()
        spider.logger.info(f"共保存 {len(self.seen)} 条电影数据")

