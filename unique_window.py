l=list(map(int,input().split()))
k=int(input())
c=0
for i in range(0,len(l)-k+1):
    s=set(l[i:i+k])
    if len(s)==k:
        print(l[i:i+k])
        c+=1
    else:
        pass
print(c)