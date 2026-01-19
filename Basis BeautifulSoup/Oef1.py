from bs4 import BeautifulSoup

print("geef de locatie van een HTML_pagina op")

with open(input(), "r", encoding="utf-8") as file:
    # Read the file content
    html_content = file.read()


soup = BeautifulSoup(html_content, 'html.parser')

print(soup.prettify())

#soup.get_text()