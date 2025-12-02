

with open("data2") as file:
    data = file.readlines()

splitted = data[0].split(",")

sum = 0

for elem in splitted:
    start, end = elem.split("-")
    
    for i in range(int(start), int(end)+1):
        word = str(i)
        word_len = len(word)
        

print(sum)