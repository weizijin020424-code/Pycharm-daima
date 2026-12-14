import requests
headers = {
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36 Edg/156.0.0.0",
    "accrpt-encoding":"gzip, deflate, br, zstd",
    "accept-language":"zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
    "referer":"https://www.bing.com/"
}
url = "https://wap.baidu.com/"
response = requests.get(url, headers=headers)
print(response.status_code)
print(response.reason)
print(response.headers.get("content-type"))
print(response.text[:200])

data = {
    'username': 'admin',
    'password': '123456',
}

response = requests.post("https://httpbin.org/post", data=data)
print(response.url)
print(response.status_code)

# 自动管理cookie
session = requests.Session()
session.post('https://example.com/login', data=data)
session.get('https://example.com/login')

