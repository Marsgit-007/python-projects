illness = {
    "Absolutism": "The belief that there are certain actions that are always right or always wrong. The belief that moral laws exist eternally and are not just human inventions",
    "Eucharist": "Meaning 'Thanksgiving'. the name Catholics use to describe the rite where the bread and wine become the body and blood of Jesus and is received by the people. Also the name for the real presence of Jesus in the Sacrament of holy Communion",
    "Evangelisation": "Literally means spreading the 'good news' which we translate as Gospel. The sharing of the Gospel and life of Jesus with others",
    "Forgiveness": "The act of pardoning someone for the offences they have caused you. Overlooking a person's  faults.",
    "punishment": "the consequences of a wrong decision and a penalty imposed by a person in authority on the person who has committed wrongdoing",
    "Relativism": "The belief that there is no moral law and that rules that governn what is right and wrong are human inventions and change from place to place and from age to age",
    "Salvation": "The belief that through Jesus' death and resurrection humanity has achieved the possibility of life forever with God",
    "Sin": "Acting against the will or laws of God"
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

