# break():the break statement is used to terminate the entire loop
#contine():the continous statement is used to skip the current iteration and the rest of the
#code will continue
#pass():the pass statement is a null statement,it does nothing but syntatically we need

#it works when iterations arrive only

#break
'''a=10
while a>1:
    print(a)
    a=a-1
    if a==6:
        break''' #prints from 10
'''a=10
while a>1:
    a=a-1
    if a==6:
        break
    print(a)''' #prints from 9

'''for i in range(20):
    if i==12:
        break
    print(i)''' #prints from 0 to 11

'''a="python"
if a=="h":
    break
print(a)'''#do not use break in if: error

'''a="python"
for i in a:
    if i=="h":
        break
    print(i)''' #o/p: p y t

#continue:
'''a=15
while a>2:
    print(a)
    a=a-1
    if a==10:
        continue''' #prints all num's coz print stmnt is in while

'''a=15
while a>2:
    a=a-1
    if a==10:
        continue
    print(a)'''#except 10,it prints all the elements

'''for i in range(25):
    if i==20:
        continue
    print(i)'''#skips 20

'''a="python"
for i in a:
    if i=="h":
        continue
    print(i)'''#skips h

#pass:place holder
'''a=30
while a>10:
    print(a)
    a=a-1
    if a==15:
        pass'''

'''for i in range(15):
    if i==8:
        pass
    print(i)'''
