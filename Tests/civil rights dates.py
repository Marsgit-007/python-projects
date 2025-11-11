words = {
    "emmet till": "1955",
    "james meredith": "1962",
    "freedom rides": "1961",
    "march on selma": "1965",
    "voting rights act": "1965",
    "malcolm x assassination": "1965",
    "march on washington": "1963",
    "civil rights bill": "1964",
    "civil rights act": "1964",
    "black panthers": "1966",
    "brown v topeka": "1954",
    "little rock": "1957",
    "greensboro sit ins": "1960",
    "march on birmingham": "1963",
    "the kerner report": "1968",
    "freedm summer": "1964",
    "assassination of MLK": "1968",
    "watts riot": "1965",
    "motgomery bus boycott": "1955",
    "votter education project": "1955"
}


score = 0

for i in words:
    word = input(i + " : ")
    if words[i].lower().strip() == word.lower():
        print("correct")
        score += 1
    else:
        print("wrong")
        print(words[i])
        print(word)

print(str(score) + "/20")
