illness = {
    "conscience": "human reasoning making moral decisions. The knowledge we have of what is right and wrong and the God given compulsion to do what is right and avoid what is evil",
    "evil": "the absence of good and the impulse to seek our own desires at the expense of the good of others which often results in suffering",
    "Free will": "the decision making part of a person's mind is called the will. A will is free if a person is able to choose right from wrong without being controlled by other forces",
    "goodness": "The quality of being like God: seeking the wellbeing of others selflessly",
    "incarnation": "'made flesh' The Christian belief that God became man in the person of Jesus, fully human and fully divine",
    "Natural law": "the moral laws of right and wrong which are universal and not dependent on human laws. The belief in natural law is the belief that moral law is discoverable by every human being and is the same for all human beings in all places at all times",
    "Privation": "the loss of absence of a quality or something that is normally present. Evil is the privation of good",
    "suffering": "pain or loss which harms human beings. Some suffering is caused by other human beings (moral evil) and some is not (natural evil)"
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

