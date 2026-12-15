
#1.Count Chatacters
a="hello world"
count=0
for i in a:
    count+=1
print(count)

#2.Reverse a string
a="python"
print(a[::-1])

#3.Palindrome String
a=input("Enter the string :")
if a==a[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
#4.Count vowels
a="interview"
count=0
for i in a:
    if i=="a" or i=="e" or i=="i"  or i=="o" or i=="u":
        count+=1
print(count)

#5.Count Consonants
a="coding"
count=0
for i in a:
    if i not in "aeiou"  :
        count+=1
print(count)

#6.Count Digits
a="py123th4"
digit=0
for i in a:
    if i.isdigit():
        digit+=1
print(digit)        

#7.Count Spaces
a="Python is fun"
space=0
for i in a:
    if i.isspace():
        space+=1
print(space)

#8.Character Occurrence
a="banana"
count=0
for i in a:
    if i=="a":
        count+=1
print(count)        

#9.Remove Spaces
a="p y t h o n"
a=a.replace(" ","")
print(a)

#10.Swap case
a="PyThOn"
for i in a:
    if i.isupper():
        print(i.lower(),end=" ")
    elif i.islower():
        print(i.upper(),end=" ")

#11.Count words
a="Data Structures and Algorithms"
words=0
for i in a.split():
    words+=1
print(words)    

#12.Longest Word
a="Machine learning is powerful"
longest=max(a)
for i in a.split():
    if len(i)>=len(longest):
        longest=i
print(longest)       


