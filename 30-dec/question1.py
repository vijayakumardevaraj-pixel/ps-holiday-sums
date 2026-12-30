# pattern printing

def pattern(rows):
    for i in range(rows, 0, -1):
        for j in range(rows - i):
            print(" ", end="")
        for k in range(2 * i - 1):
            print("*", end="")
        print()

# Lower upright pyramid
    for i in range(2, rows + 1):
        for j in range(rows - i):
            print(" ", end="")
        for k in range(2 * i - 1):
            print("*", end="")
        print()
pattern(5)        