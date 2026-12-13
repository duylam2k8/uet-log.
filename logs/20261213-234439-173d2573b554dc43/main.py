a=eval(input())
b=eval(input())
d=a.copy()
for i in b:
  if i in d:
    d[i]+=b[i]
  else:
    d[i]=b[i]
e={}
for i in sorted(d):
  e[i]=d[i]
print(e)