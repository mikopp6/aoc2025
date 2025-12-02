
cur = 50
amount = 0

with open("data1") as file:
    for line in file:
        if line[0] == "R":
            val = int(line[1:])
            for i in range(0, val):
                cur += 1
                cur %= 100
                if cur == 0:
                    amount +=1
        elif line[0] == "L":
            val = int(line[1:])
            for i in range(0, val):
                cur -= 1
                cur %= 100
                if cur == 0:
                    amount +=1


print(amount)