l=list(map(int,input().split()))
t=int(input())
r=[]
c=0
s=[]
i=0
j=0
s.append(l[0])
while i<len(l):
    if j<len(l):
        if sum(s)==t:
            c+=1
            r.append(s)
            s.pop(0)
        elif sum(s)>=t:
            i+=1
            s.pop(0)
        elif sum(s)<t:
            s.append(l[j])

print(r)
print(c)