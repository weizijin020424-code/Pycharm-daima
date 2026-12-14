from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        # headless=True 无头模式，对应 selenium --headless=new
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://quotes.toscrape.com/")
        quote_locators = page.locator(".quote")
        quotes = quote_locators.all()
        for item in quotes:
            text = item.locator(".text").text_content()
            author = item.locator(".author").text_content()
            tag_locators = item.locator(".tag").all()
            tags = [tag.text_content() for tag in tag_locators]
            dic = {
                "author": author,
                "quote": text,
                "tags": tags
            }
            print(dic)
        browser.close()

if __name__ == "__main__":
    main()