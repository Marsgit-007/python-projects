words = {
    "1": "Surgery history of unclean- overcoats worn",
    "2": "1865 = Carbolic Acid use",
    "3": "Seen Carbolic acid effect on sewage",
    "4": "Experimented -published results on 11 patients",
    "5": "Reduced deaths from 46% to 15%",
    "6": "Carbolic acid ultimately flawed - poisonous",
    "7": "Soaked bandages in acid and later a spray",
    "8": "Created antiseptic ligature ( tie veins/arteries)",
    "9": "Encouraged to wash hands",
    "10": "4 years after the Germ Theory- Pasteur"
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
