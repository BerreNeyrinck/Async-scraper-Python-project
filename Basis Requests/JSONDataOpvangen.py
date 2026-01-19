import requests

print("welke post wil je zien?")
A = input()

payload = {'id': A}
r = requests.get('http://localhost:3000/posts', params=payload)

print(r.url)
for x in r.json():
    print(f"{x["title"]} ({x["views"]} views)")


payload = {'postid': A}
r = requests.get('http://localhost:3000/comments', params=payload)

for item in r.json():
    print(f"- {item["text"]}")