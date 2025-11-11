words = {
    "1": "Early anaesthetics = ether 1846 = flammable",
    "2": "Laughing gas not get rid of all pain = coughing",
    "3": "1847- Chloroform works!",
    "4": "Tipped over jar – fell unconscious",
    "5": "1853 Queen Victoria used in childbirth",
    "6": "Was knighted for his work",
    "7": "Still a risk -= overdoses",
    "8": "Many people refused to use it",
    "9": "John Snow (cholera) designed an inhaler 1848",
    "10": "30,000 people lined streets for his funeral"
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
