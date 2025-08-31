import json

try:
    with open("phrases.json","r") as f:
        phrases = json.load(f)
except:
    phrases = []

inp = ""

while inp != "exit":
    inp = input("Enter a phrase for the trash can to have, or exit to exit: ").lower()
    if inp != "exit":
        phrases.append(inp)

with open("phrases.json","w") as f:
    json.dump(phrases,f)