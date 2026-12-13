a=tuple(map(int,input().split()))
b=int(input())
n=len(a)
b=b%n
k=a[b:]+a[:b]
print(k)
  