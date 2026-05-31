#while loop()
'''a=10
while a>1:
    print(a)'''

'''a=10
while a<1:
    print(a)'''

'''a=10
while a>1:
    print("true")'''

'''a=10
while a>1:
    print(a)
    a=a-1'''#prints upto 2

'''a=10
while a>=1:
    print(a)
    a=a-1'''#prints upto 1

'''a=10
while a>1:
    a=a-1
    print(a)'''#does'nt take 10 in this and prints upto 1

'''a=30
while a>1:
    print(a)
    a+=5'''#increment

'''a=30
while a>5:
    print(a)
    a-=1'''#decrement

'''a=10
while a<40:
    print(a)
    a+=1'''#prints to 10 to 39

#range()
'''range(): this function returns a sequence of numkbers, starting from 0 by default and increments by one by one
  and stops before a specified number'''
#start:
'''for i in range(21):
    print(i)'''

#start,stop:
'''for i in range(5,31):
    print(i)'''

#start,stop,step
'''for i in range(0,20,2):
    print(i)'''

'''for i in range(5,50,5):
    print(i)'''

'''for i in range(3,30,3):
    print(i)'''


#testcase:
'''while True:
    n=int(input())
    if n in range(91,101):
        print("Grade A")
    elif n in range(81,91):
        print("Grade B")
    elif n in range(71,81):
        print("Grade C")
    elif n in range(50,71):
        print("Grade D")
    elif n in range(0,50):
        print("fail")'''

#attendance report
'''n=int(input("no of students:"))
p=0
a=0
for i in range(1,n+1):
    status=input("enter:")
    if status in "present":
        print("present")
        p=p+1
    else:
        print("absent")
        a=a+1

print("total students:",n)
print("total present:",l)
print("total absent:",k)'''
    





