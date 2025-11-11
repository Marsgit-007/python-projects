words = {
    "1": "Life = 1514 to 1564 = start of Renaissance",
    "2": "Anatomist – studied at Padua in Italy",
    "3": "Robbed graves for skeletons",
    "4": "1st to dissect a human brain and in public!",
    "5": "1537 – Six Anatomical Tables book",
    "6": "1543 – Fabric of the Human Body - book",
    "7": "Worked with artist –realistic detailed sketches",
    "8": "Galen wrong - Human jaw one bone not two",
    "9": "Galen wrong – blood not pass thru heart wall",
    "10": "Galen wrong – 300 mistakes"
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
