import re
import scrapy
from douban_top250.items import DoubanMovieItem


class Top250Spider(scrapy.Spider):
    name = "top250"
    allowed_domains = ["movie.douban.com"]
    start_urls = ["https://movie.douban.com/top250?start=0&filter="]

    # 控制只抓前 5 页
    page_count = 0
    max_pages = 5

    def parse(self, response):
        # 检查是否被重定向到了反爬验证页
        if 'sec.douban.com' in response.url:
            self.logger.error("🚨 触发豆瓣反爬，被重定向到安全验证页，请稍后再试或更换 IP！")
            return

        movies = response.css('.grid_view li')
        self.logger.info(f"第 {self.page_count + 1} 页解析到 {len(movies)} 部电影")

        for movie in movies:
            item = DoubanMovieItem()

            # 电影名称
            item['title'] = movie.css('.hd a span:nth-child(1)::text').get()

            # 提取 .bd p 下的两行文本
            info_lines = movie.css('.bd p::text').getall()

            if info_lines:
                # 第一行：导演 + 主演
                line1 = info_lines[0].replace('\xa0', ' ').strip()
                parts = re.split(r'\s{2,}', line1)

                director_raw = parts[0].strip() if len(parts) >= 1 else ''
                actor_raw = parts[1].strip() if len(parts) >= 2 else ''

                item['director'] = director_raw.replace('导演: ', '').strip()
                item['actor'] = (
                    actor_raw.replace('主演: ', '').replace('...', '').strip()
                    if actor_raw else ''
                )

            if len(info_lines) >= 2:
                # 第二行：年份 / 国家 / 类型
                line2 = info_lines[1].replace('\xa0', ' ').strip()
                parts2 = line2.split('/')
                item['year'] = parts2[0].strip() if len(parts2) >= 1 else ''
                item['movie_type'] = parts2[2].strip() if len(parts2) >= 3 else ''

            yield item

        # 翻页控制
        self.page_count += 1
        if self.page_count < self.max_pages:
            next_url = response.css('.paginator .next a::attr(href)').get()
            if next_url:
                # meta 里加上 dont_redirect，有时能拦截验证码跳转
                yield response.follow(next_url, callback=self.parse)