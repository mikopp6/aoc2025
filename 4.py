with open("data4") as file:
    data = file.readlines()

data = list(map(lambda x: x.strip(), data))

row_count = len(data)+1
col_count = len(data[0])+1

data = list(map(lambda x: f".{x}.", data))

buffer_row = "." * (col_count+1)
data.insert(0, buffer_row)
data.append(buffer_row)

total_amount = 0
amount = 1
while amount > 0:
    amount = 0
    to_delete = []
    for i in range(1, row_count):
        for j in range(1, col_count):
            if data[i][j] != "@":continue
            adjoining = 0
            if data[i-1][j-1] == "@": adjoining +=1
            if data[i-1][j] == "@": adjoining +=1
            if data[i-1][j+1] == "@": adjoining +=1
            if data[i][j-1] == "@": adjoining +=1
            if data[i][j+1] == "@": adjoining +=1
            if data[i+1][j-1] == "@": adjoining +=1
            if data[i+1][j] == "@": adjoining +=1
            if data[i+1][j+1] == "@": adjoining +=1
            
            if adjoining < 4:
                to_delete.append((i,j))
                amount+=1
    for d in to_delete:
        new_row = f"{data[d[0]][:d[1]]}.{data[d[0]][d[1]+1:]}"
        data[d[0]] = new_row
    total_amount += amount

print(total_amount)