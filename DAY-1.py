'''
l=list(map(int,input()))
print(l)
i=int(input())
c=0
while i:
    c=c+(i%10)
    i=i//10
print(c)

'''

'''
s=int(input())
e=int(input())
c=0
for i in range(s,e+1):
    seen=[]
    while (i):       
        d=i%10
        if d in seen:
            break
        i=i//10    
        seen.append(d)  
    if i==0 :
        c=c+1  
print(c)
'''

'''
import math
    # def isprime(n):
    # j=2
    # while j*j<=n:
    #     if n%j==0:
    #         return False
    #     j+=1
    # return True
def isprime(n):
    for j in range(2,math.ceil(math.sqrt(n))+1):
        if n%j==0:
            return False
    return True
    
s=int(input())
e=int(input())
c=0
for i in range(s,e-5):
    if isprime(i) and isprime(i+6):
        c=c+1
print(c)
    
'''


s1=input()
s2=input()
l=[0]*26


