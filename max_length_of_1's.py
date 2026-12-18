l=list(map(int,input().split()))
t=int(input())
m=0
for i in range(len(l)):
    k=t
    sb=0
    for j in range(i,len(l)):
        if l[j]==0 and k==0:
            break
        elif l[j]!=0:
            sb+=1
        elif l[j]==0 and k!=0:
            sb+=1
            k-=1
    m=max(m,sb)
print(m)
