# n = 5000 이므로 O(n**2)의 알고리즘을 찾아야 한다.
import sys
n = int(input())
l = list(map(int,input().split()))

more = 0
total = 0

for i in range(n):
    more = 0
    for k in range(i+1,n):
        if l[i]<l[k]:
              more += 1
        else:
             total += more
print(total)
