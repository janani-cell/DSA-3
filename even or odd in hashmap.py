numbers = [10, 21, 30, 33, 40, 41]


count = {"even": 0, "odd": 0}

for num in numbers:
    if num % 2 == 0:
        count["even"] = count["even"] + 1
    else:
        count["odd"] = count["odd"] + 1

print(count)
