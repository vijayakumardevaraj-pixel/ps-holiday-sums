# STDIN           Function
# -----           --------
# 6               arr[] size n = 6
# -4 3 -9 0 4 1   arr = [-4, 3, -9, 0, 4, 1]
# Sample Output

# 0.500000
# 0.333333
# 0.166667
# Explanation

# There are  3 positive numbers,2  negative numbers, and 1 zero in the array.
# The proportions of occurrence are positive:3/6=0.5000000 , negative:2/6=333333  and zeros:1/6=0.166667 .

# answer
def plusMinus(arr):
    # Write your code here
    pos=0
    neg=0
    zero=0
    siz= len(arr)
    for i in arr:
        if i > 0 :
            pos+=1
        elif i < 0:
            neg+=1
        elif i == 0:
            zero+=1
    print(pos/siz)
    print(neg/siz)
    print(zero/siz) 
plusMinus([-4, 3, -9, 0, 4, 1])    