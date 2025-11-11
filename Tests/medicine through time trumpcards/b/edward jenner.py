words = {
    "1": "Born 1749 - Gloucester",
    "2": "Book 1798 = 23 cases to back up findings",
    "3": "1700’s smallpox biggest killer of children",
    "4": "Inoculation already existed",
    "5": "Rural people- cowpox 1st =no small pox 2nd",
    "6": "Milkmaid = Sarah Nelms",
    "7": "Boy – James Phipps 8 years old",
    "8": "Royal Society refused to print discovery",
    "9": "Paid for publishing himself to spread idea",
    "10": "Vacca = Latin for cow"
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
