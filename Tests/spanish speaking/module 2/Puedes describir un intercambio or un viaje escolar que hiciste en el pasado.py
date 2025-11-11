words = {
    "1": "El año pasado fui a España para experimentar la cultura española",
    "2": "En España, el instituto secundaria se llama ESO",
    "3": "Entré un instituto muy grandé y me encantá porque todo el mundo era amable.",
    "5": "Todos los dias despue del instituto visitaba monumentos y sacaba fotos. ¡Fue genial!",
    "6": "",
    "7": "",
    "8": "",
    "9": "",
    "10": ""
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
