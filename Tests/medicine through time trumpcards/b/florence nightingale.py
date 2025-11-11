words = {
    "1": "Crimean War 1854",
    "2": "38 nurses to Crimea",
    "3": "Hospital in Scutari",
    "4": "Death rate fell from 40% to 2%",
    "5": "“Notes on Nursing” book = 1859",
    "6": "Nightingale school for Nurses = 1860",
    "7": "“Notes on Hospitals” book = 1863",
    "8": "Sanitation = clean water and good drains",
    "9": "Ventilation – fresh clean air",
    "10": "Food supplies – clothing - washing"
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
