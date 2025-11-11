def sentence_maker(phrase):
    interrogatives = ("How", "What", "Why")
    capitalised = phrase.capitalize()
    if capitalised.startswith(interrogatives):
        return capitalised+"?"
    else:
        return capitalised+"."

results = []

while True:
    user_input = str(input("Say something: "))
    if user_input == "end":
        break
    else:
        results.append(sentence_maker(user_input))

print(" ".join(results))
