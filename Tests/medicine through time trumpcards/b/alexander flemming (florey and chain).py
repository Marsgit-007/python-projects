words = {
    "1": "Penicillin - microbes not chemicals",
    "2": "1928 – accident left out petri dish",
    "3": "Mould on petri dish= killed bacteria",
    "4": "Few experiments and then wrote article",
    "5": "1938 – Enter Florey and Chain",
    "6": "Got 5 year funding from USA",
    "7": "1941 proved it worked = policeman",
    "8": "2.3 million doses produced by D Day 1944",
    "9": "Nickname = “wonder drug”",
    "10": "1948 NHS = made fee for everyone"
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

print(str(score) + "/10")
