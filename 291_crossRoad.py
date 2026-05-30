# 교수님이랑 동일 (counter 범위만 변경)
from collections import deque

n = int(input())
car = []
for i in range(1,n+1):
    t,w = input().split()
    car.append([i,int(t),w])

car.append([n+1, 10**10,'A']) # car list가 비었는지 매번 확인해야 하는 귀찮음을 해결하기 위해 centinal값을 추가

ans = [-1]*(n+1)
deq = [deque() for _ in range(4)]

carIdx = 0
counter = 0

while counter <= 10**9 + 4: # 마지막 시간에 차들이 한 번에 올 경우를 대비
    tempCar = car[carIdx]
    number, time, w = tempCar
    while time <= counter:
        if w == 'A' : deq[0].append(tempCar)
        elif w == 'B' : deq[1].append(tempCar)
        elif w == 'C' : deq[2].append(tempCar)
        else : deq[3].append(tempCar)
        carIdx += 1 
        tempCar = car[carIdx]
        number, time, w = tempCar
    if deq[0] and deq[1] and deq[2] and deq[3]: break
    if not deq[0] and not deq[1] and not deq[2] and not deq[3]: 
        counter = time
        continue
    for i in range(4):
        if deq[i] and not deq[(i+3)%4]:
            x = deq[i].popleft()
            number,_,_ = x
            ans[number] = counter
            if deq[(i+2)%4] and not deq[(i+1)%4]:
                x = deq[(i+2)%4].popleft()
                number,_,_ = x
                ans[number] = counter
            break
    counter += 1

for i in range(1, n+1):
    print(ans[i])