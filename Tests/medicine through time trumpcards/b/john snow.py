words = {
    "1": "Cholera deaths= 24/48 hours",
    "2": "First said in 1849 = water key = mocked",
    "3": "1854 -20,000 Londoners died of Cholera",
    "4": "Based in Soho",
    "5": "1854 = plotted cases on a map",
    "6": "Deaths around Broad Street Pump",
    "7": "Got handle of pump removed",
    "8": "Cases fell therefore water infected",
    "9": "1855 showed findings to government",
    "10": "Nearby Cesspit found to cause for Broad St"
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
