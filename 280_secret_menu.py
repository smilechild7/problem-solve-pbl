import sys

input = sys.stdin.readline

M,N,K = map(int, input().split())
secret_code = list(map(int, input().split()[:M]))
user_input = list(map(int, input().split()[:N]))

if M>N:
    print("normal")
else:
    result = "normal"
    for i in range(N - M + 1):
        if user_input[i : i + M] == secret_code:
            result = "secret"
            break
    
    print(result)
