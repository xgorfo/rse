file = open('26_107.txt')
first_line = file.readline()
duration, flight = map(int, first_line.split())
flights = []

for _ in range(flight):
    line = file.readline()
    start, end = map(int, line.split())
    flights.append((end, start))
flights.sort()

cnt = 0
last_takeoff = 0
last_landing = 0
for landing, takeoff in flights:
    if takeoff >= last_landing:
        cnt += 1
        last_takeoff = takeoff
        last_landing = landing
print(cnt, last_takeoff)