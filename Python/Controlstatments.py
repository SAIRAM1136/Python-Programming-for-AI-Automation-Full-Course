# Conditional statements : if, if..else, elif
# Looping Statements : while, for
# Jumping statements : break , continue

#Conditional statements: 
#Print a person is eligible for vote or not
# age>=18
age = int(input("Enter the age: "))
if age>=18:
    print("Candiate is eligible for Vote")
else:
    print("Candiate is Not eligible for Vote")


# #Find a number is even or odd
number=int(input("Enter the number: "))
if number%2==0:
    print("Its a Even number")
else:
    print("Its a odd Number")

# #program to display weeknames by using elif
weekno=int(input("Enter the number: "))
if weekno==1:
    print("Sunday")
elif weekno==2:
    print("Monday")
elif weekno==3:
    print("Tuesday")
elif weekno==4:
    print("Wednesday")
elif weekno==5:
    print("Thursday")
elif weekno==6:
    print("Friday")
elif weekno==7:
    print("Saturday")
else:
    print("Invalid Number given")

# check given number is positive or negative
num=int(input("Enter the number: "))
if num>0:
    print("Given Number is Postive")
else:
    print("Given Number is Negative")

# check the largest of 2 numbers
num=int(input("Enter the number: "))
num1=int(input("Enter the number: "))
if num<num1:
    print("Given Number is Largest")
else:
    print("Given Number is Smallest")

# check the largest of 3 numbers
num=int(input("Enter the number: "))
num1=int(input("Enter the number: "))
num2=int(input("Enter the number: "))
if num<num1 and num1<num2:
    print("Given Number is Largest")
else:
    print("Given Number is Smallest")

# print week number if you provide weekname as input
weekname=input("Enter the Weekname: ")
if weekname=="Sunday":
    print("1")
elif weekname=="Monday":
    print("2")
elif weekname=="Tuesday":
    print("3")
elif weekname=="Wednesday":
    print("4")
elif weekname=="Thursday":
    print("5")
elif weekname=="Friday":
    print("6")
elif weekname=="Saturday":
    print("7")
else:
    print("Given Weekname is Invalid")


