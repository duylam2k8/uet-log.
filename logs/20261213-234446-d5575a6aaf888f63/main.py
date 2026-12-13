a=list(map(int,input().split()))
a.sort()
max=0
k=0
for i in a:
  if a.count(i)>max:
    max=a.count(i)
    k=i
print(k)