a=input().split()
d={}
for i in range(0,len(a),2):
  k=a[i]
  v=a[i+1]
  d[k]=v
d2={}
for k in d:
  n=d[k]
  d2[n]=k
print(d2)