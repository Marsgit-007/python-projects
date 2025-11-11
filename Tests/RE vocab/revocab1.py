illness = {
    "Creation ex nihilo": "creation out of nothing. Before God created the universe nothing existed. Only God can create out of nothing",
    "Evolution": "the process of mutation and natural selection which leads to changes in species over time to suit particular environments.",
    "Imago Dei": "in the image of God. The belief that human beings are uniquely a reflection of God's personhood. Unlike the other animals, human beings are rational, free and moral",
    "inspiration": "'God breathed' The belief that the Spirit of God guides an individual to act or write what is good and true.",
    "Omnipotence": "the belief that God is all powerful",
    "Revelation": "the word used to describe all of the ways in which makes himself known to human beings. Christians believe that God does this finally and fully in the person of 'Jesus Christ''",
    "Stewardship": "the duty to care for creation responsibly, as stewards rather than consumers, and to protect it for future generations.",
    "Transcendence": "existing outside of space and time; God exists a way that makes him nothing like anything else that exists, above and beyond creation."
}


score = 0

for i in illness:
    word = input(i + " : ")
    if illness[i].lower().strip() == word.lower():
        print("correct")
        score += 1
    else:
        print("wrong")
        print(illness[i])
        print(word)

print(str(score) + "/19")

