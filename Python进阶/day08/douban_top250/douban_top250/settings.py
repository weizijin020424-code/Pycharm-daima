# Scrapy settings for douban_top250 project

BOT_NAME = "douban_top250"
SPIDER_MODULES = ["douban_top250.spiders"]
NEWSPIDER_MODULE = "douban_top250.spiders"

# ===== 核心反爬配置（覆盖刚才的 403） =====
# 伪装成浏览器，豆瓣强制要求
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

# 完整的请求头，缺一不可，尤其是 Accept-Language
DEFAULT_REQUEST_HEADERS = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}

# 关闭 Cookie 追踪（豆瓣会用 Cookie 检测爬虫）
COOKIES_ENABLED = False

# 关闭 robots.txt 协议
ROBOTSTXT_OBEY = False

# ===== 限速与重试机制 =====
CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 3  # 稍微加大延时
RANDOMIZE_DOWNLOAD_DELAY = True

# 遇到 403 等错误时自动重试
RETRY_ENABLED = True
RETRY_TIMES = 3
RETRY_HTTP_CODES = [403, 418, 500, 502, 503, 504]

# ===== 启用 Pipeline =====
ITEM_PIPELINES = {
    'douban_top250.pipelines.DoubanTop250Pipeline': 300,
}

FEED_EXPORT_ENCODING = "utf-8"