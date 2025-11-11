words = {
    "Dehydrate": "To become weak by losing to much water from the body",
    "Democracy": "A system of running the country",
    "Domestic system": "A system where people worked in their homes instead of factories",
    "Drawers": "A mining job",
    "Emigrated": "Moved to another country to live",
    "Empire": "A collection of colonies ruled by one mother country",
    "Enclosed farms": "Farms made of strips of land",
    "Engineer": "A person who plans and builds machines, roads and buildings",
    "Entrepreneur": "A business person who takes risks",
    "Epidemic": "Rapid spread of a disease",
    "Ether": "A colourless liquid used as an anaesthetic",
    "Evolve": "Gradual change",
    "Exported": "Sent out to other countries, usually to be sold",
    "Factory system": "A system where people worked in factories to make goods",
    "Flying shuttle": "A 1733 invention that speeded up weaving",
    "Fuller": "A person who cleans, bleaches and presses cloth",
    "Gallows": "A wooden frame used to hang criminals",
    "Gruel": "A type of porridge",
    "Home secretary": "The government official responsible for law and order",
    "Immigration": "Coming to a foreign country in order to settle there",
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

print(str(score) + "/20")

