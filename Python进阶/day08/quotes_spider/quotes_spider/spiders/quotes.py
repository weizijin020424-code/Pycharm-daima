import scrapy
from quotes_spider.items import QuotesSpiderItem


class QuotesSpider(scrapy.Spider):
    name = "quotes"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com"]

    def parse(self, response):
        page = response.meta.get('page', 1)
        if page > 3:
            print('已翻到第三页')
            return
        quotes = response.css('div.quote')
        for quote in quotes:
            items = QuotesSpiderItem()
            items['text'] = quote.css('span.text::text').get()
            items['author'] = quote.css('small.author::text').get()
            yield items

        next_page = response.css('li.next a::attr(href)').get()
        if next_page:
            yield response.follow(next_page, callback=self.parse, meta={'page': page + 1})

