import sys
from collections import deque

# A 오른쪽 D 오른쪽 C 오른쪽 B 오른쪽 A

N = int(input())

A = deque()
B = deque()
C = deque()
D = deque()

l = []
ans = []
# def run(a,b,c,d):   


for i in range(N):
    temp = input().split()
    l.append((int(temp[0]),temp[1]))
    ans.append(-1)
print(l)

t = 0




# N개의 줄을 출력 (i 차량이 도로를 통과한다면 통과하는 시각, 아니면 -1)