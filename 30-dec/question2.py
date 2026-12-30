# box pattern

def boxpattern(size):
    for i in range(size):
        for j in range(size):
        # Print star on first/last row or first/last column
            if i == 0 or i == size - 1 or j == 0 or j == size - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
boxpattern(10)        