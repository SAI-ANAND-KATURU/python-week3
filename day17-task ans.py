#square()
'''n=int(input())
for i in range(n):
    for j in range(n):
        print("*",end=" ")
    print()'''

#right angle
'''n=int(input())
for i in range(1,n+1):
    print("*"*i)'''

#reverse right angle
'''n=int(input())
for i in range(n,0,-1):
    print("*"*i)'''

#pyramind
'''n=int(input()) 
for i in range(1,n):
    for j in range(n-i-1):#for spaces
        print(" ",end="")
    for stars in range(i):#for stars
            print("* ",end="")
    print()'''

#reverse pyrmaind
'''n=int(input())
for i in range(n+1):
    for j in range(i):
        print(" ",end="")
    for stars in range(n-i):
        print("* ",end="")
    print()'''


    

    
