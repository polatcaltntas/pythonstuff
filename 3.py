liste = [1, 2, 1, 3, 2,
    [4, 5, 4, 6, 5],
    [1, 1, 2, [7, 8, 7, 9, 8]],
    3]

def check_list(items, seen):
    newlist = []
    for value in items:
        if isinstance(value, list):
            newlist.append(check_list(value, seen))
        elif value not in seen:
            seen.append(value)
            newlist.append(value)
    return newlist

print(check_list(liste, []))