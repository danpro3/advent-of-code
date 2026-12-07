# %% 2026 day 6 part 1
# data = [(x[0], int(x[1:])) for x in open('inputs/input_01_test.txt','r').read().splitlines()]
# lines = open('inputs/input_05.txt','r').read().splitlines()
# nums = [int(line) for line in lines]
# grid = [list(line) for line in lines]
# _ = [print(''.join(x)) for x in grid]; print()

# lines = open('inputs/input_06_test.txt','r').read().splitlines()
lines = open('inputs/input_06.txt','r').read().split()
# print(lines)

# build a dictionary of connections
from collections import defaultdict
connections = defaultdict(set)
for line in lines: 
    # split the line into a -> b connections
    a = line.split('-')
    b = a[1].split(',')
    # print(a,b)
    connections[a[0]].update(b)
    for i in range(len(b)):
        connections[b[i]].update([a[0]])
# _ = [print(x, connections[x]) for x in connections]

# find the corners (ie, have 2 connections) 
# and put them in a todo list
todo = []
for ID in connections:
    if len(connections[ID]) == 2:
        todo.append(ID)
print(f'total IDs: {len(connections)}, corner IDs: {todo}')
visited = todo.copy()
while len(todo) > 1:  # stop with 1 more to check. That's the middle
    # print(len(todo))
    ID = todo.pop(0)  # depth first search
    checkIDs = connections[ID]
    for checkID in checkIDs:
        if checkID not in visited:
            visited.append(checkID)
            todo.append(checkID)
print(f'len(visited): {len(visited)}')
print(f'part 1: middle ID: {todo}')

