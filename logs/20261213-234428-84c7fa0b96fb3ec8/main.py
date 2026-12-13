a=list(map(int,input().split()))
po=0
negga=0
ze=0
for i in a:
  if i>0:
    po+=1
  elif i<0:
    negga+=1
  else:
    ze+=1
dic={'positives':po,"negatives":negga,'zeros':ze}
print(dic)