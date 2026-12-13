a=input().split()
d={}
for i in a:
  p=i.split(":")
  key=p[0]
  value=p[1]
  if key not in d:
    d[key]=[value]
  else:
    d[key]+=[value]
  
 
print(d)