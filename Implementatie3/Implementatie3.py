import click
import requests
import json
import re
from spellchecker import SpellChecker
from collections import Counter



p = re.compile(r'"(.+)"')


@click.command()
@click.option('--website',nargs=1, type=str, required=True) #how to increase to inf??
def visit(website):
    r = requests.get(website)
    result = p.findall(r.text)
    better_counter = Counter(result) 
    print(better_counter)
    
if __name__ == "__main__":
    visit()
