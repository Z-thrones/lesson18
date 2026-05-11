def add(P , Q):
    return P + Q
def subtract(P , Q):
   return P - Q
def multiply(P , Q):
   return P * Q
def divide(P , Q):
     return P / Q
print("a)ADD")
print("b)SUBTRACT")
print("c)MULTIPLY")
print("d)DIVIDE")
choice = input("Choose from these options and insert the answer here(write a , b , c or d): ")
num1 = int(input("Enter a number: "))
num2 = int(input("Enter another number: "))
if choice == "a":
    ans1 =  add(num1 , num2)
    print(ans1)
if choice == "b":
    ans2 = subtract(num1 , num2)
    print(ans2)
if choice == "c":
    ans3 = multiply(num1 , num2)
    print(ans3)
if choice == "d":
    ans4 = divide(num1 , num2)
    print(ans4)