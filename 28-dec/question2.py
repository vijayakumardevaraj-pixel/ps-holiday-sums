# You are in charge of the cake for a child's birthday.
# It will have one candle for each year of their total age. 
# They will only be able to blow out the tallest of the candles.
# Your task is to count how many candles are the tallest.
# Example
# candles =[4,4,1,3]
# The tallest candles are 4 units high. 
# There are 2 candles with this height, so the function should return 2.


# answer

def birthdayCakeCandles(candles):
    # Write your code here
    high=candles[0]
    for i in candles:
        if high < i:
            high =i
    con=0
    for i in candles:
        if high == i:
            con+=1
    return con                
print(birthdayCakeCandles([4,4,1,3]))