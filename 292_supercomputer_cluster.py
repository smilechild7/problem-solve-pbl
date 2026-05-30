# 비용이 딱 맞아떨어질 때도 가능!
# 이진탐색까지 적용해야 시간 안에 해결 가능!


N,B = map(int, input().split())

performance = list(map(int,input().split()))

def calculate_cost(min_performance):
    cost = 0
    for p in performance:
        if p < min_performance:
            cost += (min_performance - p)**2
    return cost 

min_performance = 10**18
for p in performance:
    if p < min_performance:
        min_performance = p

# if calculate_cost(min_performance) > B:
#     print(min_performance)
# else:
#     while calculate_cost(min_performance) <= B:
#         min_performance += 1
#     print(min_performance-1)

target_performance = 10**9
while True:
    if calculate_cost(target_performance) > B:
        target_performance = int(target_performance/2)
    else: break

low = min_performance
high = target_performance*10
while True:
    mid = int((low+high)/2)
    if mid == low: break
    else:
        if calculate_cost(mid) > B:
            high = mid
        else:
            low = mid
print(low)    
    
