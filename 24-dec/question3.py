# Staircase detail

# This is a staircase of size n=4 :

#    #
#   ##
#  ###
# ####
# Its base and height are both equal to . It is drawn using # symbols and spaces. The last line is not preceded by any spaces.

# Write a program that prints a staircase of size n.

# answer

def staircase(n):
    # Write your code here
    for i in range(1,n+1):
        print(" "*(n-i)+"#" * i)
staircase(5)        