## decision making statements
b=23
if b%2==0:
    print("the b is even number")
else:
    print("the b is not even number")

    ## check the number is even and odd
num=54
if num%2==0:
     print("the num is even number")
else:
    print("the number is odd number")    


signal=input("enter your signal: ")
if signal=="red":
    print("stop")
elif signal=="yellow":
    print("ready")
elif signal=="green":
    print("go")
else:
    print("invalid signal")

## comparison operators in contarol statements
   

# write a program to check the bus pass is free or senior citizen or pay the full price
age=int(input("enter the age:"))

if age<=5:
    print("the bus pass is free")
elif age>=60:
    print("the bus pass is senior citizen")
else:
    print("pay the full price")
#write a program to check the time is breakfast time or lunch time or dinner time
time=int(input("enter the time"))
if time>=8:
    print("the time is breakfast time")
elif time>=1:
    print("the time is lunch time")
elif time>=8:
    print("the time is dinner time")
else:
    print("it's not meal time")
 ## write a program to check the person is eligible for a library membership or senior citizen or regular membership
age=int(input("enter the age"))
if age<=18:
    print("the person eligible for a library membership")
elif age<=60:
    print("the person is senior citizen")
else:
    print("the person is regular membership")
## write a program to check the number is postive or negative or zero
num=int(input("enter the number"))
if num>0:
    print("the number is postive")
elif num<0:
    print("the number is negative")
else:
    print("the number is zero")
# write a program to check the number is even or odd
b=int(input("enter the number"))
if b%2==0:
    print("the number is even")
else:
    print("the number is odd")
# write a program to check the largest of two numbers 
a=10
b=5
if a>b:
    print("a is larger then b")
elif b>a:
    print("b is lrager then a")
else:
    print("both numbers are equal")
# write a program to check the largest of three numbers
a=int(input("enter the value of a"))
b=int(input("enter the value of b"))
c=int(input("enter the value of c"))
if a>b:
    print("a is lrager then b")
elif b>c:
    print("b is larger then c")
elif c>a:
    print("c is larger then a")
else:
    print("all numbers are equal")
#write a program to check the person is eligible for voting or not
age=int(input("enter the age"))
if age>=18:
    print("the person is eligible for voting")
else:
    print(" the person is not eligible for voting")
# write a program to check the student grade
marks=int(input("enter the student marks"))
if marks>=90:
    print("the student is grade A")
elif marks>=70:
    print("the student is grade B")
elif marks >= 50:
    print("the student is grade C")
elif marks<=50:
    print("the student is fail")

a=int(input("enetr the value of a"))
b=int(input("enter the value of b"))
print("1,addtion 2.substraction 3. multiplication 4.division")
choice=int(input("enter your choice"))
if choice==1:
    print("the result is ",a+b)
elif choice==2:
    print("the result is ",a-b)
elif choice==3:
    print("the result is ",a*b)
elif choice==4:
    print("the result is ",a/b)
else:
    print("invalid choice")










