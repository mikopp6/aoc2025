
with open("data5_1") as file:
    checklist = file.readlines()

checklist = list(map(lambda x: x.strip(), checklist))

rangelist = []

for itemrange in checklist:
    start, end = itemrange.split("-")
    start = int(start)
    end = int(end)
    rangelist.append(range(start,end+1))

amount = 0

fresh = []

for item in rangelist:
    fresh.extend(item)


print(len(fresh))