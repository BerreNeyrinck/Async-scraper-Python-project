import requests
import json

print("Wat wil je doen?")
print("1. Een nieuwe post aanmaken")
print("2. Een comment toevoegen aan een bestaande post")

A = input()

payload = {}

if( A == "1"):
    print("geef nu de title van de post op: ")

    payload = {'title': input(), 'views': 0}
    trueP = json.dumps(payload)
    r = requests.post("http://localhost:3000/posts", data=trueP)
    print(r.text)

elif( A == "2"):
    print("geef de ID van de film waarvoor je een comment wilt indienen: ")
    ID = input()
    print("geef hier je comment in: ")
    comment = input()

    payload = {'text': comment, 'postId': ID}
    trueP = json.dumps(payload)
    r = requests.post("http://localhost:3000/comments", data=trueP)
    print(r.text)