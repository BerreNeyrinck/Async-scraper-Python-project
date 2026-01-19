import click
import requests
from spellchecker import SpellChecker
import re
from collections import Counter
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin
from urllib.error import HTTPError
import urllib.robotparser
import aiohttp
import asyncio

p = re.compile(r'\w+')

spell = SpellChecker(language="nl")
rp = urllib.robotparser.RobotFileParser()
absolute_links = set()
UNWANTED_TAGS = {'html', 'script', 'style', 'div', 'span', 'a', 'button', 'link', 'img', 'www', 'script', 'style'}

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
    print(counter)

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
                rp.set_url(website) #SETUP ROBOT READER FOR CURRENT WEBSITE
                rp.read()
                
                for link in soup.find_all('a'):
                    found = link.get('href')
                    if found:
                        base_link = urlparse(found)
                        if(rp.can_fetch(base_link)): #IS BASE LINK DISALLOWED IN ROBOT.TXT (is it allowed to be read and accessed)
                            if not base_link.scheme:
                                new_links.add(urljoin(website, base_link.path)) 
                            else:
                                new_links.add(base_link.geturl())
                        else:
                            continue    
                absolute_links.update(new_links)

                if current_depth < max_depth:
                    gatherStack = [async_visit(website, counter, session, visitedLinks, current_depth + 1, max_depth)for website in new_links]
                    print(f"about to visit: {len(gatherStack)} websites")
                    await asyncio.gather(*gatherStack) 
                    print("ALL DONE")
            else:
                if current_depth > max_depth:
                    print("MAX DEPTH REACHED")
                else:
                    print("ALREADY VISITED")
    except HTTPError as err:
        if err.code == 404:
            print(f"Something went wrong visiting {website}, ERROR 404 NOT FOUND")
        if err.code == 403:
            print(f"Something went wrong visiting {website}, ERROR 404 FORBIDDEN")
        else:
            print(f"Something went wrong visiting {website}, GENERAL ERROR MESSAGE")

def sync_visit(website, counter, visitedLinks, current_Depth, max_depth):
    print(f"Visiting: {website}, Depth: {current_Depth}")

    if current_Depth <= max_depth and website not in visitedLinks:
        visitedLinks.add(website)  # Mark website as visited
        r = requests.get(website)
        
        counter.update(extractWords(r))
        soup = BeautifulSoup(r.text, 'html.parser')

        new_links = set()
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


def extractWords(text):
    result = p.findall(text)
    known_words = spell.known(result) 
    known_words = filter(known_words)
    return known_words