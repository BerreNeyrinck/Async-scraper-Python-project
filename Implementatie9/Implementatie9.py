import click
import requests
from spellchecker import SpellChecker
import re
from collections import Counter
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin
import aiohttp
import asyncio

p = re.compile(r'\w+')

spell = SpellChecker(language="nl")
absolute_links = set()
UNWANTED_TAGS = {'html', 'script', 'style', 'div', 'span', 'a', 'button', 'link', 'img', 'www', 'script', 'style'}

@click.command()
@click.option('--website',nargs=1, type=str, required=True) 
@click.option('--max_depth', default=2, help="Maximum depth to crawl")
@click.option('--asynchronous', is_flag=True, required=False, default=False)
def crawl(website, max_depth, asynchronous):
    print("CALLED CRAWLER")
    counter = Counter()
    visitedLinks = set()
    if(not asynchronous):
        sync_visit(website, counter, visitedLinks, 0, max_depth)
    else:
        asyncio.run(async_main(website, counter, visitedLinks, 0, max_depth))
    print(counter)

async def async_main(website, counter, visitedLinks, current_depth, max_depth):
    async with aiohttp.ClientSession() as session:
        await async_visit(website, counter, session, visitedLinks, current_depth, max_depth)

async def async_visit(website, counter, session, visitedLinks, current_depth, max_depth):
    async with session.get(website) as response:
        print(f"Asynchronously visiting: {website}, Depth: {current_depth}")

        if current_depth <= max_depth and website not in visitedLinks:
            visitedLinks.add(website)  # Mark the website as visited
            text = await response.text()
            
            result = p.findall(text)
            # unknown_words = spell.unknown(result)
            known_words = spell.known(result) #note GEEEEN IDEE HOE IK EEN SET AAN WOORDEN IN EEN LIJST KAN VERANDEREN
            known_words = filter(known_words)
            counter.update(known_words)
            soup = BeautifulSoup(text, 'html.parser')
            new_links = []

            for link in soup.find_all('a'):
                found = link.get('href')
                if found:
                    base_link = urlparse(found)
                    if not base_link.scheme:
                        new_links.append(urljoin(website, base_link.path))  # Resolve relative links, stops "error changed during iter- error"
                    else:
                        new_links.append(base_link.geturl())
            absolute_links.update(new_links) #I have no idea how or why this works though

            #just look at my logbook..this was NOT fun to figure out, personal quote: WHYYYYYYYYYYYYYYYYYYYYYYYYYYYYY 
            #previous code just looped same URL 
            if current_depth < max_depth:
                for website in new_links:
                    if website not in visitedLinks:
                        await async_visit(website, counter, session, visitedLinks, current_depth + 1, max_depth)
        else:
            if current_depth > max_depth:
                print("MAX DEPTH REACHED")
            else:
                print("ALREADY VISITED")

def sync_visit(website, counter, visitedLinks, current_Depth, max_depth):
    print(f"Visiting: {website}, Depth: {current_Depth}")

    if current_Depth <= max_depth and website not in visitedLinks:
        visitedLinks.add(website)  # Mark the website as visited
        r = requests.get(website)
        
        result = p.findall(r.text)
        # unknown_words = spell.unknown(result)
        known_words = spell.known(result) #note GEEEEN IDEE HOE IK EEN SET AAN WOORDEN IN EEN LIJST KAN VERANDEREN
        known_words = filter(known_words)
        counter.update(known_words)
        soup = BeautifulSoup(r.text, 'html.parser')
        new_links = []

        for link in soup.find_all('a'):
            found = link.get('href')
            if found:
                base_link = urlparse(found)
                if not base_link.scheme:
                    new_links.append(urljoin(website, base_link.path))  # Resolve relative links, stops "error changed during iter- error"
                else:
                    new_links.append(base_link.geturl())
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
        if word.isdigit() or len(word) == 1 or word in UNWANTED_TAGS:
            continue
        filtered.append(word)  
    return filtered

if __name__ == "__main__":
    crawl()
