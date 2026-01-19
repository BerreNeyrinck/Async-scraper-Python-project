import click
import requests
from spellchecker import SpellChecker
import re
from collections import Counter
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin

p = re.compile(r'\w+')

@click.command()
@click.option('--website',nargs=1, type=str, required=True) #how to increase to inf??
def crawl(website):
    counter = Counter()
    sync_visit(website, counter)

def sync_visit(website, counter: Counter):
    r = requests.get(website)
    result = p.findall(r.text)
    spell = SpellChecker(language='nl')
    unknown_words = spell.unknown(result)
    known_words = [word for word in result if word not in unknown_words]
    counter.update(known_words)
    print(counter)    

    soup = BeautifulSoup(r.text, 'html.parser')

    print("██████████")

    for link in soup.find_all('a'):
        found = link.get('href')
        # print(found)

        base_link = urlparse(found)
        if(not base_link.scheme):
            absolute_link = urljoin(website, base_link.path)
            print(absolute_link)
        else:
            print(base_link.geturl())



if __name__ == "__main__":
    crawl()



