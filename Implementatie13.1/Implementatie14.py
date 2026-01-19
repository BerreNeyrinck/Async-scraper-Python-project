import click
import requests
from spellchecker import SpellChecker
import re
from collections import Counter
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin
from urllib.error import HTTPError
import aiohttp
import asyncio

import scrapy
import urllib.robotparser
import nltk
nltk.download()

p = re.compile(r'\b[a-zA-Z]+\b') #made by chatGPT at 28-11-2024 AFTER implementation of all steps. This is to ensure only actual dutch words make it past the filter
#in short. I am fed up that 'gubhi84jn' passes a spellchecker set to dutch even with a seperate method created to filter.

spell = SpellChecker(language="de")
rp = urllib.robotparser.RobotFileParser()
absolute_links = set()
UNWANTED_TAGS = {'html', 'script', 'style', 'div', 'span', 'a', 'button', 'link', 'img', 'www', 'script', 'style'}

def extractWords(text):
    result = p.findall(text)
    unknown = spell.unknown(result) 
    filtered_list = [x for x in result if x not in unknown]
    return filtered_list

@click.command()
@click.option('--website',nargs=1, type=str, required=True) 
@click.option('--max_depth', default=1, help="Maximum depth to crawl")
@click.option('--asynchronous', is_flag=True, required=False, default=False)
def crawl(website, max_depth, asynchronous):
    print("CALLED CRAWLER")
    counter = Counter()
    visitedLinks = set()
    if(not asynchronous):
        sync_visit(website, counter, visitedLinks, 0, max_depth)
    else:
        asyncio.run(async_main(website, counter, visitedLinks, 0, max_depth))

    text = ' '.join(counter).lower()
    tokens = nltk.word_tokenize(text) #Hoe exact de zoekopdracth werkt (NN, NP, PS, R, ect..) is nog uit te zoeken
    tags = nltk.pos_tag(tokens)
    nouns = [word for word,pos in tags if (pos == 'NN')]
    print(counter)
    print("------------------------------------------------ NOUNS ------------------------------------------------")
    print(nouns)

async def async_main(website, counter, visitedLinks, current_depth, max_depth):
    async with aiohttp.ClientSession() as session:
        await async_visit(website, counter, session, visitedLinks, current_depth, max_depth)

async def async_visit(website, counter, session, visitedLinks, current_depth, max_depth):
    try:
        async with session.get(website) as response:
            print(f"Asynchronously visiting: {website}, Depth: {current_depth}")
            if current_depth <= max_depth and website not in visitedLinks:
                visitedLinks.add(website) 
                text = await response.text()
                
                counter.update(extractWords(text))
                soup = BeautifulSoup(text, 'html.parser')

                new_links = set()
                parsed_url = urlparse(website)
                robots_url = f"{parsed_url.scheme}://{parsed_url.netloc}/robots.txt"
                rp.set_url(robots_url)
                rp.read()

                for link in soup.find_all('a'):
                    found = link.get('href')
                    if found:
                        resolved_link = urljoin(website, found)
                        if rp.can_fetch("*", resolved_link):
                            new_links.add(resolved_link)
                        else:
                            print(f"Blocked by robots.txt: {resolved_link}")
                
                absolute_links.update(new_links)

                if current_depth < max_depth:
                    gatherStack = [async_visit(link, counter, session, visitedLinks, current_depth + 1, max_depth) for link in new_links]
                    print(f"About to visit: {len(gatherStack)} websites")
                    await asyncio.gather(*gatherStack) 
                    print("All done")
            else:
                if current_depth > max_depth:
                    print("MAX DEPTH REACHED")
                else:
                    print("ALREADY VISITED")
    except aiohttp.ClientError as err:
        print(f"Something went wrong visiting {website}: {err}")


def sync_visit(website, counter, visitedLinks, current_Depth, max_depth):
    print(f"Visiting: {website}, Depth: {current_Depth}")

    if current_Depth <= max_depth and website not in visitedLinks:
        visitedLinks.add(website)  # Mark website as visited
        r = requests.get(website)
        
        result = extractWords(r.text)
        counter.update(result)
        soup = BeautifulSoup(r.text, 'html.parser')
        new_links = set()

        #this was a lot more difficult to find out than it should have been.. Original implementation caused prepetual "false" in if statement.
        #causing no more recursion, fixed it by properly assigning rp.set_url after some stackoverflow searching
        parsed_url = urlparse(website)
        robots_url = f"{parsed_url.scheme}://{parsed_url.netloc}/robots.txt"
        rp.set_url(robots_url)
        rp.read()

        for link in soup.find_all('a'):
            found = link.get('href')
            if found:
                resolved_link = urljoin(website, found)
                if rp.can_fetch("*", resolved_link):
                    new_links.add(resolved_link)
                else:
                    print(f"Blocked by robots.txt: {resolved_link}")        
        absolute_links.update(new_links)

        #just look at my logbook..this was NOT fun to figure out, personal quote: WHYYYYYYYYYYYYYYYYYYYYYYYYYYYYY 
        #previous code just looped same URL 
        if current_Depth < max_depth:
            for link in new_links:                
                if link not in visitedLinks:
                    sync_visit(link, counter, visitedLinks, current_Depth + 1, max_depth)
    else:
        if current_Depth > max_depth:
            print("MAX DEPTH REACHED")
        else:
            print("ALREADY VISITED")

def filter(input):
    filtered = []
    for word in input:
        # Check word length, unwanted tags, and alphanumerics
        if (
            len(word) > 1 and  # Exclude single characters
            word.lower() not in UNWANTED_TAGS and  # Exclude unwanted tags
            p.match(word)  # Only allow pure alphabetic words
        ):
            filtered.append(word)
    return filtered

if __name__ == "__main__":
    crawl()


# @click.option('--websites',nargs=1000, type=str, required=True) #Je kan zoveel websites meegeven als je wilt
# def scrapyCrawler(websites):
#     Spider = QuotesSpider()
#     Spider.start_urls = websites
#     Spider.parse()

class QuotesSpider(scrapy.Spider):
    name = "quotes"
    start_urls = [
        "https://quotes.toscrape.com/tag/humor/",
    ]

    def parse(self, response):
        for quote in response.css("div.quote"):
            yield {
                "author": quote.xpath("span/small/text()").get(),
                "text": quote.css("span.text::text").get(),
            }

        next_page = response.css('li.next a::attr("href")').get()
        if next_page is not None:
            yield response.follow(next_page, self.parse)