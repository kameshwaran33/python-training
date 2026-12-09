temperature = [31, 29, 34, 36, 30]

lowest = temperature[0]

for i in temperature:
    if i < lowest:
        lowest = i

print("Lowest temperature:", lowest)
