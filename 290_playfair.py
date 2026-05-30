# 혼자 풀어서 맞은 문제, 조금 귀찮음

from collections import deque

message = input()
key = input()


alphabets = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'
alphabet_list = list(alphabets)

key_table = ['J']*25


key_list = list(key)
key_list_undup = deque()
used = set()

table_idx = 0
alphabet_idx = 0

for s in key_list:
    if s in used:
        continue
    else:
        key_list_undup.append(s)
        used.add(s)

for i in range(25):
    if len(key_list_undup) > 0 :
        s = key_list_undup.popleft()
        key_table[i] = s
    else:
        while alphabet_idx < 25:
            s = alphabet_list[alphabet_idx]
            if s in used:
                alphabet_idx += 1
                continue
            else:
                key_table[i] = s
                alphabet_idx += 1
                break

table = [['J']*5 for _ in range(5)]
for i in range(5):
    for j in range(5):
        table[i][j] = key_table[5*i + j]



messeage_deque = deque(message)
message_devided = deque()

while len(messeage_deque) > 0:
    s1 = messeage_deque.popleft()
    if len(messeage_deque) == 0:
        message_devided.append(s1)
        break
    s2 = messeage_deque.popleft()

    if s1 == s2:
        messeage_deque.appendleft(s2)
        message_devided.append(s1)
        if s2 == 'X':
            message_devided.append('Q')
        else:
            message_devided.append('X')
    else:
        message_devided.append(s1)
        message_devided.append(s2)

if len(message_devided)%2 == 1:
    message_devided.append('X')

ans = ''

def find (s):
    for i in range(5):
        for j in range(5):
            if table[i][j] == s:
                return i,j
    return -1,-1

while len(message_devided) > 0:
    s1 = message_devided.popleft()
    s2 = message_devided.popleft()

    x1,y1 = find(s1)
    x2,y2 = find(s2)

    if x1 == x2:
        s1 = table[x1][(y1+1)%5]
        s2 = table[x2][(y2+1)%5]
    elif y1 == y2:
        s1 = table[(x1+1)%5][y1]
        s2 = table[(x2+1)%5][y2]
    else:
        s1 = table[x1][y2]
        s2 = table[x2][y1]

    ans = ans + s1 + s2

print(ans)



        