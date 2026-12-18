l=list(map(int,input().split()))
t=int(input())
r=[]
for i in range(0,len(l)):
    for j in range(i,len(l)):
        if l[i]+l[j]==t:
            r.append([l[i],l[j]])
        else:
            pass
print(*r)
print(len(r))