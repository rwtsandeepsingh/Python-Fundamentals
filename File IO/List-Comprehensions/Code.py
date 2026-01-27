squares = [] 
for i in range(6):
   squares.append(i*i)

print(squares); 
# list comprehensions
cubes = [(i*i*i) for i in range(6) if(i%2 == 1)]; 
print(cubes); 

nums = [-2, -4, 0, 1, -5, 2, 4, 3] 
nums = [0 if(val < 0) else val for val in nums]
print(nums); 