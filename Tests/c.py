words = {
    "conscience": "human reasoning making moral decisions, the knowledge we have of what is right and wrong and the God given compulsion within all human beings to do what is right and to avoid what is evil",
    "Evil": "the absence of good and the impulse to seek our own desires at the expense of teh good of others which often results in suffering",
    "free will": "the decision making part of a person's mind is called the will. A will is free if a person is able to choose from right and wrong without being controlled by other forces",
    "goodness": "the quality of being like God: seeking the wellbeing of others selflessly",
    "incarnation": "'made flesh' The Christian belief that God became man in the person of Jesus, fully human and fully divine",
    "natural law": "the moral laws of right and wrong which are universal and not dependent on human laws. The belief in natural law is the belief that the moral law is discoverable by every human being and is the same for all human beings in all places at all times",
    "privatation": "the loss or absence of a quality or something that is normally present. Evil is a privatation of good",
    "suffering": "pain or loss which harms human beings. Some suffering is caused by other human beings(moral evil), some is not(natural evil)"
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

print(str(score) + "/24")
