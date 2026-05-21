import sys

input = sys.stdin.readline


class Meat:
    def __init__(self, room="", time_table=None):
        self.room = room
        self.time_table = [0] * 9 if time_table is None else time_table

    def reservation(self, start, end):
        for i in range(end - start):
            self.time_table[start - 9 + i] = 1

    def remain_time(self):
        print("Room " + self.room + ":")

        available_ranges = []
        start = None
        for i in range(9):
            hour = i + 9
            if self.time_table[i] == 0 and start is None:
                start = hour
            elif self.time_table[i] == 1 and start is not None:
                available_ranges.append((start, hour))
                start = None

        if start is not None:
            available_ranges.append((start, 18))

        if len(available_ranges) == 0:
            print("Not available")
        else:
            print(str(len(available_ranges)) + " available:")
            for s, e in available_ranges:
                print(f"{s:02d}-{e:02d}")


meating_room = []

N, M = map(int, input().split())

for _ in range(N):
    room_name = input().strip()
    meating_room.append(Meat(room=room_name))

meating_room.sort(key=lambda x: x.room)

for _ in range(M):
    room_name, start, end = input().split()
    for r in meating_room:
        if r.room == room_name:
            r.reservation(int(start), int(end))
            break

for i in range(len(meating_room)):
    meating_room[i].remain_time()
    if i != len(meating_room) - 1:
        print("-----")
