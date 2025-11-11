illness = {
    "Death": "the end of physical life. When the physical body ceases completely to function",
    "Eternal Life": "the term used to refer to life in heaven after death. Also, the phrase Jesus uses to describe a state of living as God intends which leads to this life in heaven",
    "Heaven": "those who have accepted God’s grace and forgiveness in this life will enjoy an eternal existence in God’s presence in the next life. This face to face encounter with God is what we call Heaven",
    "Hell": "those who through the exercise of their own free will ultimately reject God’s grace and forgiveness, will have chosen to live eternally outside of God’s presence. This total lack of God for all eternity is what we call Hell",
    "Judgement": "the belief that each individual will be held to account by God for the things they do, or fail to do, during their lives",
    "Magisterium": "the teaching authority of the Church, exercised by the bishops in communion with the Pope. The magisterium is given grace by the Holy Spirit to faithfully interpret the Scriptures and Tradition",
    "Resurrection": "the raising of the body to life again after death. Christians believe that Jesus has already experienced resurrection and that all people will experience it at the end of time",
    "Soul": "the eternal part of a human being given at conception which lives on after the death of the body. Also a name for a human being’s rational nature – their mind"
}

score = 0

for i in illness:
    word = input(i + " : ")
    if illness[i].lower().strip() == word.lower():
        print("correct")
        score += 1
    else:
        print("wrong")
        print("Expected: ", illness[i])
        print("Your answer: ", word)

print(str(score) + "/" + str(len(illness)))
