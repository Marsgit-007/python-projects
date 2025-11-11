list = [None]

while True:
    link = input()
    if link=="stop":
        print(list)
        break
    else:
        list.append(str(link))

