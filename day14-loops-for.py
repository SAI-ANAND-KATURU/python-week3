#for,while,range,break,continu,pass
#for loop:sequence iterations
'''a=[10,20,30,40,50]
for i in a:
    print(i)'''

'''a=[10,20,30,40,50]
for i in a:
    print(a)'''

'''a=[10,20,30,40,50]
for i in a:
    print(i,end=" ")''' #used to print in same line

'''a=[10,20,30,40,50]
for i in a:
    print(i)
print(type(a))
print(type(i))'''#list

'''a=(5,6,7,8)
for i in a:
    print(i)
print(type(a))
print(type(i))'''#tuple

'''a={10,20,30}
for i in a:
    print(i)
print(type(a))
print(type(i))''' #set

a={"year":2026,"vj":"city","Date":27}
'''for i in a:
    print(i)  #it will print only key values for dict
print(type(a))
print(type(i))'''

'''for i in a.keys():
    print(i)
print(type(a))
print(type(i))'''

'''for i in a.values():
    print(i)
    print(type(a))
    print(type(i))'''

'''for i in a.items():
    print(i)
    print(type(a))
    print(type(i))''' #items stores in tuple

'''a="codegnan"
for i in a:
    print(i,end=" ")'''

'''a=[3.4,5.6,8.9]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''fruits=["apple","banana","mango"]
for i in fruits:
    print(i)
    print(type(fruits))
    print(type(i))'''

'''a=[5+9j,2+8j]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

#task:
'''a=["codegnan","python","course"]
b=[]
for i in a:
    b.append(i.upper())
print(b)'''

#further methods:
'''b=str(a)
print(b.upper())'''

'''b=[]
for i in a:
    print(i.upper(),end=" ")'''

#task
a=[70,90,80,47]
'''b=0
for i in a:
    b+=i
print("marks:",b)'''

#further method:
'''for i in a:
    i+=i
print(i)'''#wrong: we wont get exact value
