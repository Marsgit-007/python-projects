words = {
    "1": "Born A.D 129",
    "2": "studied in egypt where dissection was allowed",
    "3": "Surgeon Gladiator School",
    "4": "Doctor to Emperor Marcus Aurelius",
    "5": "Theory of the Opposites",
    "6": "Runny nose – phlegm-= eat hot spicy food",
    "7": "Anatomy a focus – dissected monkeys",
    "8": "Arteries carry blood not air",
    "9": "Proved brain controls voice via a pig",
    "10": "Produced around 300 written works"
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
