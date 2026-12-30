# Print a 4-row triangle where numbers count upward continuously (1, 2, 3, 4...) without resetting on each row.

def hii(rows):
    num = 1
    for i in range(1, rows + 1):
        for j in range(i):
            print(num, end=" ")
            num += 1
        print()
hii(5)        