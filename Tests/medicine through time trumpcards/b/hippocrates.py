words = {
    "1": "Doctor and teacher 460 B.C to 370 B.C",
    "2": "Greek – Island of Kos",
    "3": "Four Humours – need to be balanced",
    "4": "Black Bile – Yellow Bile –Blood - Phlegm",
    "5": "Wrote over 300 medical books",
    "6": "Nosebleed = too much blood",
    "7": "Leeches – cups – purge to get rid of blood",
    "8": "Gave us Hippocratic Oath – code for doctors",
    "9": "Observation key – keep records",
    "10": "Nick name = Father of Medicine"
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
