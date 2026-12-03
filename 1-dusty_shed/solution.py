occurrences = {}

with open("input") as f:
    for line in f:
        num = int(line)

        if num not in occurrences:
            occurrences[num] = 0

        occurrences[num] += 1

ids_by_occurrence = sorted(occurrences.keys(), key=lambda num: occurrences[num])

top3 = ids_by_occurrence[-3:]
top3_mult = top3[0] * top3[1] * top3[2]

bot3 = ids_by_occurrence[:-3]
bot3_mult = bot3[0] * bot3[1] * bot3[2]

print("Top 3 multiplied:")
print(top3_mult)
print("")
print("Bottom 3 multiplied:")
print(bot3_mult)
