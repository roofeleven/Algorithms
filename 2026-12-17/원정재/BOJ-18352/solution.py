import sys

input = sys.stdin.readline

city_count, road_count, target_distance, start_city = map(int, input().split())

roads = [[] for _ in range(city_count + 1)]
for _ in range(road_count):
    from_city, to_city = map(int, input().split())
    roads[from_city].append(to_city)

visited = [False] * (city_count + 1)
visited[start_city] = True

current_cities = [start_city]
for step in range(target_distance):
    next_cities = []
    for city in current_cities:
        for next_city in roads[city]:
            if not visited[next_city]:
                visited[next_city] = True
                next_cities.append(next_city)
    current_cities = next_cities

current_cities.sort()
if current_cities:
    for city in current_cities:
        print(city)
else:
    print(-1)
