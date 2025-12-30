def add(number1,number2):
    return number1+number2

def subtract(number1,number2):
    return number1-number2

def multiply(number1,number2):
    return number1*number2

def divide(number1,number2):
    return number1/number2

number1=int(input("Enter the first number"))
number2=int(input("Enter the second number"))
print("please select any option")
print("1. add")
print("2. subtract")
print("3. multiply")
print("4. divide")
choice=int(input("Enter your choice"))
if choice==1:
    result=add(number1,number2)
elif choice==2:
    result=subtract(number1,number2)
elif choice==3:
    result=multiply(number1,number2)
elif choice==4:
    result=divide(number1,number2)
else:
    print("Wrong Option")
print("result=",result)


