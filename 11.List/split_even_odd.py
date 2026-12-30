# function to split even and odd 
def split_even_odd(nums):
    evens = []
    odds = []
    for x in nums:
        if x % 2 == 0:
            evens.append(x)
        else:
            odds.append(x)
    return evens, odds


data = [12, 7, 4, 9, 0, 15, 8, 3]
evens, odds = split_even_odd(data)
print("Evens:", evens)  
print("Odds:", odds)   
