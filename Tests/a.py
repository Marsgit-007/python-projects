words = {
    "land ships": "tanks",
    "last post": "tune used at military funerals ",
    "Limey": "British sailor",
    "listening post": "forward position usually set beyond barbed wire",
    "logistics": "the art of moving and quartering troops",
    "Maxim gun": "quick firing machine gun",
    "MC": "Medical Corps",
    "MD": "Medical Doctor",
    "Mills bomb": "British hand grenade",
    "nose dive": "A pilot’s tactic of pouncing down from above",
    "ordnance": "Military materiel and supplies",
    "pillbox": "concrete machine gun post",
    "Quartermaster": "army officer in charge of supplies, rations, ammunition and fuel",
    "RAF": "Royal Air Force",
    "Reich": "German for kingdom",
    "reparations": "payment or other compensation",
    "sap": "tunnel used to approach the enemy positions to plant high explosives",
    "shrapnel": "small metal balls exploded from a shell in fight",
    "stand-to": "highest state of military alert",
    "Tommy": "British private soldier"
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
