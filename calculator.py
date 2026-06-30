num_1=eval(input("Enter the value 1 : "))
num_2=eval(input("Enter the value 2 : "))
opr=input("Enter the operator (+,-,*,/): ")

if opr=="+":
    print(num_1 + num_2)
elif opr=="-":
    print(num_1 - num_2)
elif opr=="*":
    print(num_1 * num_2)
elif opr=="/":
    print(num_1 / num_2)
else:
    print("Invalid operator")
