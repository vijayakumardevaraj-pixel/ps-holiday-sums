# Given a square matrix, calculate the absolute difference between the sums of its diagonals.

# For example, the square matrix  is shown below:

# 1 2 3
# 4 5 6
# 9 8 9  
# The left-to-right diagonal = 1+5+9=15
# The right-to-left diagonal = 3+5+9=17
# Their absolute difference is 15 - 17 =2

def diagonalDifference(arr):
    # Write your code here
    a=0
    b=0
    le=len(arr)
    for i in range(le):
        a=a+arr[i][i]
        b=b+arr[i][le-1-i]
        
    if a > b:
        return a - b
    else:
        return b-a
a = diagonalDifference([[11, 2, 4], [4, 5, 6], [10, 8, -12]])    
print(a)