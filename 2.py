

with open("data2") as file:
    data = file.readlines()

splitted = data[0].split(",")

sum = 0

for elem in splitted:
    start, end = elem.split("-")
    
    for i in range(int(start), int(end)+1):
        word = str(i)
        word_len = len(word)

        invalid = False
        check_twos = False
        check_threes = False
        check_fours = False
        check_fives = False

        if word_len%2 == 0 and word_len != 2: check_twos = True
        if word_len%3 == 0 and word_len != 3: check_threes = True
        if word_len%4 == 0 and word_len != 4: check_fours = True
        if word_len%5 == 0 and word_len != 5: check_fives = True

        for idx in range(word_len):
            if idx == 0: continue
            if word[idx] != word[idx-1]: 
                invalid = False
                break
            else:
                invalid = True
        
        if invalid: 
            sum+=i
            continue

        if check_twos:
            for idx in range(0, word_len, 2):
                if idx == 0: continue
                if word[idx-2:idx] != word[idx:idx+2]:
                    invalid = False
                    break
                else:
                    invalid = True
        if invalid: 
            sum+=i
            continue

        if check_threes:
            for idx in range(0, word_len, 3):
                if idx == 0: continue
                if word[idx-3:idx] != word[idx:idx+3]:
                    invalid = False
                    break
                else:
                    invalid = True
        if invalid: 
            sum+=i
            continue

        if check_fours:
            for idx in range(0, word_len, 4):
                if idx == 0: continue
                if word[idx-4:idx] != word[idx:idx+4]:
                    invalid = False
                    break
                else:
                    invalid = True
        if invalid: 
            sum+=i
            continue
        if check_fives:
            for idx in range(0, word_len, 5):
                if idx == 0: continue
                if word[idx-5:idx] != word[idx:idx+5]:
                    invalid = False
                    break
                else:
                    invalid = True
        if invalid: 
            sum+=i
            continue
            

print(sum)