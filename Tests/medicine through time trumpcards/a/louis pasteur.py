words = {
    "1": "French- scientist not a a doctor",
    "2": "1861= Germs cause disease ( beer = sour?)",
    "3": "1864 -more evidence to support this",
    "4": "Did not know which germ = which disease",
    "5": "Stroke in 1868 = kept going",
    "6": "Demo public – airtight/no germs open/germs",
    "7": "Animal vaccines = anthrax + Chicken cholera",
    "8": "1885 Rabies vaccine-human- 1st since Jenner",
    "9": "Better microscopes 1850 +",
    "10": "Supported funded by French gov"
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
