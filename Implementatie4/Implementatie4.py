import click
import requests
import json
import re
from collections import Counter
from bs4 import BeautifulSoup



p = re.compile(r'"(.+)"')

# q = re.compile(r"((https:)+.*\S)")

linksList = []

@click.command()
@click.option('--website',nargs=1, type=str, required=True) #how to increase to inf??
def visit(website):
    r = requests.get(website)
    result = p.findall(r.text)
    better_counter = Counter(result) 

    # dictLinks = dict(better_counter)
    print(better_counter)

    soup = BeautifulSoup(r.text, 'html.parser')

    for link in soup.find_all('a'):
        found = link.get('href')
        print(found)
        linksList.append(found)
    print("██████████")
    print(linksList)

    

if __name__ == "__main__":
    visit()



        # for item in dictLinks:
        # resultLinks = q.findall(item)
        # if(resultLinks):
        #     if(resultLinks[0][0] not in links):
        #         links.append(resultLinks[0][0].strip())
        #         print(resultLinks[0][0])