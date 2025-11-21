# Loop : A block of statements which we can execute multiple times
# We have to use range() for looping
# Range: it will print the values between the range

print(list(range(10))) #passing single parameter
print(list(range(2,8))) #passing Mutilple parameters
print(list(range(2,15,3))) #passing 3 parameters

#Print only odd numbers between 1-10
print(list(range(1,10,2))) #[1, 3, 5, 7, 9]

#Print only even numbers between 1-10
print(list(range(0,10,2))) #[0, 2, 4, 6, 8]

#Negative paramteres inside the range()
print(list(range(10,1,-1))) #[10, 9, 8, 7, 6, 5, 4, 3, 2]

#---------------------------------------------------------------------------
#Looping Statements : for and while loops -->  initilization, condition, incrementation

#WHILE LOOP
#print 1--10 numbers
a=int(input("Enter the number: "))
while a<=10:
    print((a))
    a=a+1
    
#Print 1-10 numbers in descending order
a=int(input("Enter the number: "))
while a>=1:
    print(a)
    a=a-1

#FOR LOOP
#print 1--10 numbers using for loop
for a in range(1,11):
    print(a)


#print only even numbers between 0-20
for a in range(0,21,2):
    print(a)

#print only odd numbers between 1-20
for a in range(1,20,2):
    print(a)

#Print 10-1 numbers in descending order
for a in range(10,0,-1):
    print(a)

#print 5 table till 100 
for a in range(5,101,5):
    print(a)

