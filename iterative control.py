# 1.First N  natural number
for i in range(1,11,1):
    print(i)

#2.Even Number
for i in range(2,11,2):
    print(i)

#3.odd number
for i in range(1,11,2):
    print(i)
    
#4.Multiples of 3
for i in range(1,8,1):
    a=i*3
    print(a)

#5.Multiples of 5
for i in range(1,6,1):
    a=i*5
    print(a)

#6.Multiples of 2
n=int(input("Enter N Number: "))    
for i in range(1,n,1):
    a=i*2
    print(a)

#7.Multiples of 2or3    
n=int(input("Enter N Number: "))    
for i in range(1,n+1):
   if(i%2==0)or(i%3==0):
       print(i)
    
#8.Multiples of 2or5or7    
n=int(input("Enter N Number: "))    
for i in range(1,n+1):
   if(i%2==0)or(i%5==0)or(i%7==0):
       print(i)    

#9.Multiples of 3or5or7    
n=int(input("Enter N Number: "))    
for i in range(1,n+1):
   if(i%3==0)or(i%5==0)or(i%7==0):
       print(i)    

#10. Sum all digits
n=int(input("Enter no :"))
sum=0
while(n>0):
    digits=n%10
    sum=sum+digits
    n=n//10
print("Sum Of All Digits :",sum)    

#11.Count numbers digits
count=0
n=int(input("Enter no:"))
while(n>0):
    n=n//10
    count+=1
print(count)

#12.Facttors
n=int(input("Enter no: "))
for i in range(1,n+1):
    if(n%i==0):
        print(i)

#13.Count factor
count=0
n=int(input("Enter No: "))
for i in range(1,n+1):
    if(n%i==0):
        count+=1    
print(count)

#14.Prime no Check
count=2
n=int(input("Enter no: "))
for i in range(2,n//2):
    if(n%i==0):
        count+=1
if count==2:
    print("Prime Number")
else:
    print("No Prime Number")

#15.Prime N Number
n=int(input("Enter no: "))
for num in range(2,n+1):
    count=0
    for i in range(1,num+1):
        if(num%i==0):
            count+=1
    if count==2:
        print(num)
        
#16.Greatest common factor
n=10
m=20
for i in range(n,0,-1):
    if(n%i==0)and(m%i==0):
                  print(i)
                  break;
                  
#17.Common factor
n=8
m=12
for i in range(1,n,1):
    if(n%i==0)and(m%i==0):
                  print(i)
                  
#18.Fibonacci Series
n=int(input("Enter No: "))
m=0
k=1
for i in range(n):
    print(i,end='')
    m,k=k,m+k
    
#19.Factorial Calculation
n=int(input("Enter No: "))
for i in range(1,n,1):
    n=n*i
    print(n)

#20 Sum of Even or Odd Number
even=0
odd=0
for i in range (1,15):
    if i%2==0:
        even+=i
    else:
        odd+=i
print("Sum of Even:",even)
print("Sum of Odd:",odd)

#Palindrome Number Check
n=int(input("Enter No: "))
orginal=n
reverse=0
while n>0:
    digits=n%10
    reverse=reverse*10+digits
    n=n//10
if orginal==reverse:
    print("Palindrome No")
else:
    print("Not Palindrome No")

#.22 Armstrong Number Check
n=int(input("Enter No:"))
n1=n
n2=n
digits=0
while n>0:
    n//=10
    digits+=1
total=0
while n>0:
    r=n%10
    total=total+(r**digits)
    n//=10
if total==n2:
    print("Armstrong No ")
else:
    print("Not Armstrong No ")
    

#23.Pattern Printing Practice
for i in range(1,6,1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()    

i=1
while i<=5:
    j=1
    while j<=i:
        print(j,end=" ")
        j+=1
    print()
    i+=1




       
