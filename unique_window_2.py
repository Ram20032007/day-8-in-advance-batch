s = input("Enter the string: ")
m=0
p=""
for i in range(len(s)):
    for j in range(i,len(s)):
        s1=set(s[i:j])
        l=len(p)
        if len(s[i:j])==len(s1):
            p=max(l,len(s[i:j]))
            print(p)
        else:
            pass
print(p)