#list comprehension
'''a=["codegnan","python","course"]
b=str(a)
print(b.upper())'''

'''for i in a:
    print(i.upper(),end=" ")'''

#syntax
#a=[expression for variable in collection/range]
'''a=[i.upper() for i in a]
print(a)'''

#input:a=[2,3,4,5,6,8,12,13]
#output:a=[4,9,16,25,36,64,155,169]
'''a=[2,3,4,5,6,8,12,13]
a=[i**2 for i in a]
a=[i*i for i in a]
a=[pow(i,2) for i in a]
print(a)'''

'''a=["vj","hyd","vzg"]
b=[i.title() for i in a]
print(b)'''

#if-usage in list comprehension
'''a=[i for i in range(16)]
print(a)'''

'''a=[i for i in range(16) if i%2==0]
print(a)'''

'''a=[i*i for i in range(16) if i%2==0]
print(a)'''

'''f=["banana","kiwi","dragon","berry","mango","apple"]
r=[i for i in f if "a" in i]
print(r)'''

'''f=["banana","kiwi","dragon","berry","mango","apple"]
r=[i for i in f if "a" in i]
print(r)'''

#no-elif usage in list comprehension

#if-else usage in list comprehension
'''a=[i*i if i%2==0 else i*5 for i in range(21)]
print(a)'''

'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(5)] #instead of 5 we can use len(5)
print(c)'''


