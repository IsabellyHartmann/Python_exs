nums = [1,2,3,4,5,6,7,8,9,10]
numsmultiplos = [num*2 if num % 3 == 0 else num for num in nums]
print(numsmultiplos)