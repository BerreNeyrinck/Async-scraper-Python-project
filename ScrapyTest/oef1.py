import scrapy

def scrapyCrawler(websites):
    Spider = QuotesSpider(websites)
    Spider.start_urls = websites
    Spider.parse(websites)

class QuotesSpider(scrapy.Spider):
    name = "quotes"
    start_urls = []  # Remove hardcoded URLs

    def __init__(self, websites):
        super(QuotesSpider, self).__init__()  # Call parent constructor
        self.start_urls = websites

    def parse(self, response):
        print("PARSING")
        for quote in response.css("div.quote"):
            yield {
                "author": quote.xpath("span/small/text()").get(),
                "text": quote.css("span.text::text").get(),
            }

        next_page = response.css('li.next a::attr("href")').get()
        if next_page is not None:
            yield response.follow(next_page, self.parse)


# Example usage
websites = ["https://quotes.toscrape.com/tag/humor/", "https://quotes.toscrape.com/tag/inspirational/"]
scrapyCrawler(websites)