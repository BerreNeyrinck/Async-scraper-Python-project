from bs4 import BeautifulSoup

print("geef de locatie van een HTML_pagina op")

with open(input(), "r", encoding="utf-8") as file:
    # Read the file content
    html_content = file.read()


soup = BeautifulSoup(html_content, 'html.parser')

images = soup.find_all('img')

for jpg in images: #list
    img_src = jpg.get('src') #list
    if(img_src.endswith("jpg")):
        print(img_src)