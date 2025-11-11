words = {
    "1": "Born 1578 – trained Cambridge and Padua",
    "2": "Doctor to James I and Charles I = support",
    "3": "Believed in observation like Sydenham",
    "4": "Inspired by technology –new water pump",
    "5": "Proved veins one way street = valves",
    "6": "Galen wrong = blood not through septum",
    "7": "1628 = Anatomical Account of the motion of heart and blood” = Book",
    "8": "Blood reused not constantly made",
    "9": "Dissected humans and cold blooded animals",
    "10": ""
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
