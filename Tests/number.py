try:
    f = open("art.txt", "r")
    print("".join([line for line in f]))
except:
    pass


while True:
    a = int(input("What positive integer would you like to start the sequence with?:").strip())
    if a <= 0:
        print("please use a positive integer")
        break
    list = [a]

    while True:
        n = list[-1]
        n = int(n)

        if n % 2 == 0:
            state = "even"
        else:
            state = "odd"
        if state == "odd":
            result = n * 3 + 1
        elif state == "even":
            result = n / 2

        list.append(int(result))
        if result == 1:
            break
        else:
            pass

    if list == [2, 1.0]:
        print([2, 1, 4])
    else:
        print(list)
