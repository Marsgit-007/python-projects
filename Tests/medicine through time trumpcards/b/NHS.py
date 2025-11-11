words = {
    "1": "1911 –National Insurance – workers covered",
    "2": "1942 – Beveridge Report - 5 giant problems",
    "3": "5G’S Want, disease, ignorance,squalor,idleness",
    "4": "Free medical care during WW2",
    "5": "1948 set up – Labour Government",
    "6": "By 1950 = 17 million pairs of glasses",
    "7": "By 1950 = 9 million false teeth.",
    "8": "Now 2,500 hospitals and GP surgeries",
    "9": "Big Polio, TB vaccination drives",
    "10": "Increased life expectancy - 83 in 2015"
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
