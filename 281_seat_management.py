import sys

input = sys.stdin.readline

N, M, Q = map(int, input().split())

not_yet = [1]*10000
seat_id = []
seat = [(-1,-1)]*10000
left = [0]*10000

seats = [[-1]*M for _ in range(N)]
seats_safety = [[100.0]*M for _ in range(N)]

def mark_safety(x,y):
    for i in range(N):
        for j in range(M):
            distance = ((x-i)**2+(y-j)**2)**0.5
            if(seats_safety[i][j] > distance):
                seats_safety[i][j] = distance

def update_safety():
    for i in range(N):
        for j in range(M):
            seats_safety[i][j] = 100.0
    for i in range(len(seat_id)):
        x,y = seat[seat_id[i]]
        mark_safety(x,y)

def has_adjacent_occupied(x, y):
    directions = [(-1,0), (1,0), (0,-1), (0,1)]
    for dx, dy in directions:
        nx = x + dx
        ny = y + dy
        if(0 <= nx < N and 0 <= ny < M and seats[nx][ny] != -1):
            return True
    return False

def try_seat(id):
    highest_safety = -1
    x = -1
    y = -1

    if(len(seat_id) == 0):
        seats[0][0] = id
        seat_id.append(id)
        not_yet[id] = 0
        seat[id] = (0,0)
        mark_safety(0,0)
        return [True, 1, 1]

    for i in range(N):
        for j in range(M):
            if(seats[i][j] != -1):
                continue
            if(has_adjacent_occupied(i,j)):
                continue
            cal_safety = seats_safety[i][j]
            if(cal_safety > highest_safety):
                highest_safety = cal_safety
                x = i
                y = j
    if(x == -1):
        return [False, 0, 0]
    else:
        seats[x][y] = id
        seat_id.append(id)
        not_yet[id] = 0
        seat[id] = (x,y)
        mark_safety(x,y)
        return [True, x+1, y+1]

def out(id):
    x,y = seat[id]
    seats[x][y] = -1
    seat[id] = (-1,-1)
    left[id] = 1
    seat_id.remove(id)
    update_safety()
    return [True,x+1,y+1]

def lunch_in(id):
    if(not_yet[id] == 1):
        result_arr = try_seat(id)
        if(result_arr[0] == True):
            print(str(id+1) + " gets the seat (" +str(result_arr[1])+", "+str(result_arr[2])+").")
        else:
            print("There are no more seats.")
    elif(seat[id] != (-1,-1)):
        print(str(id+1) + " already seated.")
    elif(left[id] == 1):
        print(str(id+1) + " already ate lunch.")
    
def lunch_out(id):
    if(not_yet[id] == 1):
        print(str(id+1) + " didn't eat lunch.")
    elif(seat[id] != (-1,-1)):
        result = out(id)
        print(str(id+1) + " leaves from the seat ("+str(result[1])+", "+str(result[2])+").")
    elif(left[id] == 1):
        print(str(id+1) + " already left seat.")



for i in range(Q):
    task, id = map(str, input().split())
    id = int(id) - 1
    if(task == "In"):
        lunch_in(id)
    elif(task == "Out"):
        lunch_out(id)
