temperature = [31, 29, 34, 36, 30]

highest = temperature[0]

for i in temperature:
    if i > highest:
        highest = i

print("Highest temperature:", highest)
