import sys

input = sys.stdin.readline

T = int(input())


arr1 = [[0] * 7 for _ in range(5)]
arr2 = [[0] * 7 for _ in range(5)]

def convert_num(str):
    if(str == "."):
        return [0,0,0,0,0,0,0]
    num = int(str)
    if(num == 0):
        return [1,1,1,0,1,1,1]
    elif(num == 1):
        return [0,0,1,0,0,1,0]
    elif(num == 2):
        return [1,0,1,1,1,0,1]
    elif(num == 3):
        return [1,0,1,1,0,1,1]
    elif(num == 4):
        return [0,1,1,1,0,1,0]
    elif(num == 5):
        return [1,1,0,1,0,1,1]
    elif(num == 6):
        return [1,1,0,1,1,1,1]
    elif(num == 7):
        return [1,1,1,0,0,1,0]
    elif(num == 8):
        return [1,1,1,1,1,1,1]
    elif(num == 9):
        return [1,1,1,1,0,1,1]
    else:
        return [0,0,0,0,0,0,0]

def result(A, B):
    result = 0
    for i in range(7):
        if(A[i]!=B[i]):
            result = result + 1
    return result

for j in range(T):
    sum = 0
    A, B = map(int, input().split())
    s_A = str(A) 
    s_B = str(B)
    for i in range(5-len(s_A)):
        s_A = "."+s_A
    
    for i in range(5-len(s_B)):
        s_B = "."+s_B

    for i in range(5):
        sum = sum + result(convert_num(s_A[i]),convert_num(s_B[i]))
    print(sum)