#Beginner Level (Basic loop syntax & logic)

#Write a program to print numbers from 1 to 10 using a for loop.
x=1
while x<=10:
    print(x,end=' ')
    x+=1
#Print all even numbers between 1 and 50.
x=1
while x<=50:
    if x%2==0:
        print(x,end=" ")
    x+=1

#Print the multiplication table of a number (take input from the user).
x=int(input('enter the number'))
y=1
while y<=10:
    print(x*y,end=" ")
    y+=1

#Print the sum of first 10 natural numbers using a loop.
x=1
y=0
while x<=10:
    y=y+x
    x+=1
print(y)

#Write a program to print the elements of a list using a for loop.
y=[1,2,3,4,5,6,7,8]
x=0
while x<len(y):
    print(y[x],end=' ')
    x+=1

#Write a program to print the reverse of a string using a loop.
y='avinash'
for i in range(1,len(y)+1):
    print(y[-i],end='')

#Print all odd numbers from 1 to 100 using a while loop.
x=1
while x<=100:
    if x%2!=0:
        print(x,end=' ')
    x+=1

#Write a program to find the factorial of a number using a loop.
x=int(input('enter the number'))
y,z=1,1
while y<=x:
    z=z*y
    y=y+14
print(z)

#Write a program to print the squares of numbers from 1 to 10.
x=1
while x<=10:
    print(x*x)
    x+=1
#Intermediate Level (Nested loops & patterns)

#Write a program to display the multiplication table from 1 to 5 using nested loops.
x=1
while x<=5:
    y=1
    while y<=10:
        print(y*x,end=' ')
        y+=1
    print()
    x+=1

#Print all prime numbers between 1 and 100.
for i in range(2,100):
    for x in range(2,i):
        if i%x==0:
            break
    else:
        print(i)


#Write a program to calculate the average of numbers in a list using a loop.
x=[1,2,3,4,5,6,7]
z=0
for i in x:
    z=z+i
y=z/len(x)
print(y)

#Write a program to print the Fibonacci series up to n terms.
n=int(input('enter the number:'))
x=[0,1]
a=0
b=1
for i in range(3,n+1):
    y=a+b
    x.append(y)
    a=b
    b=y
print(x)
#Print numbers from 10 to 1 using a for loop (reverse order).
for i in range(10,0,-1):
    print(i,end=' ')

#Advanced Level (Loop control, comprehensions, and logic)

#Write a program that prints all numbers from 1 to 100, but: Skip multiples of 3 using continue Stop if number is greater than 80 using break
for i in range(1,101):
    if i>80:
        break
    elif i%3==0:
        continue
    print(i,end=' ')

#Write a program to check if a number is palindrome using a loop.
a=input('enter the string')
k=''
x=1
while x<=len(a):
    k=k+a[-x]
    x+=1
print(k)
if a in k:
    print('it is palindrome')
else:
    print('not palindrome')

#Use a loop to count how many vowels are present in a given string.
k=input('enter the string:')
s=['a','e','i','o','u']
count=0
for i in k:
    if i in s:
        count=count+1
print(count)
#Write a program to remove duplicates from a list using a loop.
a=[1,2,4,7,6,2,1]
for i in a:
    if a.count(i)>1:
        a.remove(i)
print(a)
#Create a program that prints the following pattern:
5 4 3 2 1
4 3 2 1
3 2 1
2 1
1

x=5
while x<=5 and x>0:
    k=x
    while k<=5 and k>0:
        print(k,end=' ')
        k=k-1
    print()
    x=x-1
#Write a program to find the largest element in a list using a loop.
a=[13,2,9,4,10,12]
b=a[0]
for i in a:
    if i>b:
        b=i
print(b)


#Write a program to display the sum of all odd and even numbers separately from a list.
x=[1,2,3,4,5,6,7,8,9]
a=0
b=0
for i in x:
    if i%2==0:
        a=a+i
    elif i%2!=0:
        b=b+i
print(f'sum of even numbers is {a}')
print(f'sum of odd numbers is {b}')
#Write a program to find all numbers divisible by 7 but not by 5 between 1 and 100.
a=[]
for i in range(1,100):
    if i%7==0 and i%5!=0:
        a.append(i)
print(a)

#Write a program to reverse a list using a loop (without using reverse() or slicing).
a=[1,2,3,4,5,6,7]
b=[]
k=len(a)
for i in range(-1,-k-1,-1):
    b.append(a[i])
print(b)

