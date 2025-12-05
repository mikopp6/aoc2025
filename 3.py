with open("data3") as file:
    lines = file.readlines()

total = 0
for line in lines:
    line = line.strip()
    jolt = [0] * 12
    jolt_string = ""
    jolt_idx = [0] * 12
    start_index = -1
    
    for i in range(12):
        for idx, j in enumerate(line):
            if idx <= start_index:
                continue
            end_index = len(line)-abs(i-12)
            if idx > end_index:
                break
            j = int(j)
            if j > jolt[i]:
                jolt[i] = j
                jolt_idx[i] = idx
        jolt_string += str(jolt[i])
        start_index = jolt_idx[i]
        pass

    total += int(jolt_string)

print(total)