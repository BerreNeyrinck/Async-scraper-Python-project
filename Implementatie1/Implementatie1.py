import click
import requests
import json

@click.command()
@click.option('--website',nargs=1, type=str, required=True) #how to increase to inf??
def visit(website):
    r = requests.get(website)
    print(r.text)

    
if __name__ == "__main__":
    visit()
