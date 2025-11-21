# Variables:
# A variable is used to store data 
# memory allocated when the values are stored in Variables
# every variable must have some datatype

#assigning values to different variables in different lines
a=10
b=10.5
c=10.7
print(a,b,c)

#assigning values to different variables in Same line
a,b,c=10,10.5,"SaiRam"
print(a,b,c)

#assigning same value to different variables in Same line
a=b=c='Sairam'
print(a,b,c)

#swaping the numbers to variables
x=1
y=2
print(x,y)
y,x=x,y
print(x,y)

#value change in the variable
a=100
print(a)
a='python'
print(a)

#deleting the variables
a=10
b=10.5
c=10.7

print(a,b,c)
del(a)
print(a,b,c)
