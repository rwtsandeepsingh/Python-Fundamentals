try:
   x = int(input("Enter x: "))
   ans = 10/x
except ZeroDivisionError:
   print("Devide by zero is not allowed")
except ValueError:
   print("x should be non zero integer")
else:
   print(f"answer: {ans}")