a=list(map(int,input().split()))
k=int(input())
b=[]
for i in range(len(a)):
  for j in range(i+1,len(a)):
    if a[i]+a[j]==k and (a[i],a[j]) not in b:
      b.append((a[i],a[j]))
for i in range(len(b)):
  for j in range(i+1,len(b)):
    if b[i][0]>b[j][0]:
      b[i],b[j]=b[j],b[i]
print(b)