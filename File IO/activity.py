# Word Search
word = "Python"
with open("data.txt","r") as f:
   for i in range(4):
      data = f.readline(); 
      # print(data)
      if(word in data):
         print(f"Python exists in line {i+1}")
         break
