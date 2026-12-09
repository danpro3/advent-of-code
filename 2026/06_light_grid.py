# data = [(x[0], int(x[1:])) for x in open('inputs/input_01_test.txt','r').read().splitlines()]
# lines = open('inputs/input_05.txt','r').read().splitlines()
# nums = [int(line) for line in lines]
# grid = [list(line) for line in lines]
# _ = [print(''.join(x)) for x in grid]; print()

# %% 2026 day 6 part 1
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
middle = todo[0]
print(middle)

# %% part 2
from collections import defaultdict

dirs = [(1,0),(0,1),(-1,0),(0,-1)]
grid = dict()
placed : set[str] = set()
empty = list() # grid location needs filling
flags = {'1':(0,0), '2':(0,0), '3':(0,0), '2026':(0,0)}

def add_empties(coords): # add the 4 directions
    for dir in dirs:
        x,y = (coords[0]+dir[0],coords[1]+dir[1])
        if (x,y) not in grid and (x,y) not in empty and abs(x) <= 20 and abs(y) <=20:
            empty.append((x,y))

def place_item(coords, item):
        grid[(coords[0],coords[1])] = item
        placed.add(item)
        add_empties((coords[0],coords[1]))
        # if coords[0] == 0:
        #     print(f'{(coords[0],coords[1])}: {item}')
        if item in ['1','2','3','2026']:
            print(f'item found: {item}, {(coords[0],coords[1])}')
            flags[item] = (coords[0],coords[1])

# add the first 5 points
grid[(0,0)] = middle
placed.add(middle)
# print(connections[middle])
# {'882', '680', '698', '499'}
i = 0
# for item in ['882', '680', '499', '698']: # try this orientation
for item in ['698','882', '680', '499']: # try this orientation
    grid[dirs[i]] = item
    placed.add(item)
    add_empties(dirs[i])
    i += 1
# _ = [print(key, grid[key]) for key in grid]
# print(empty)

# now start populating the grid
while len(empty) > 0:
    x,y = empty.pop(0)
    neighbors = list()
    possibles : set[str] = set()
    for dir in dirs:
        if (x+dir[0],y+dir[1]) in grid:
            neighbors.append(grid[(x+dir[0],y+dir[1])])
    # print(f'x,y: {(x,y)}, neighbors: {neighbors}')

    # check the number of neighbors
    if len(neighbors) == 1:
    # if that 1 neighbor has 3 neighbors, then we can place it
        neighbors2 = connections[neighbors[0]]#   if yes, we can place it, if not put it back
        if len(neighbors2 & placed) == 3:
            # we can place it along the edge
            # print(f'{(x,y)}; n = {neighbors}, n2: {neighbors2}')
            possibles = neighbors2 - placed
            if len(possibles) > 0:
                item = (neighbors2 - placed).pop()
                # print(f'1 neighbor: adding: {(x,y)} -> {item}, grid size:{len(grid)}')
                place_item((x,y), item)
            else:
                empty.append((x,y))
        else:
            # print(f'1 neighbor: skipping')
            empty.append((x,y))

    elif len(neighbors) == 2: 
        # we can place it in the corner
        possibles = connections[neighbors[0]] & connections[neighbors[1]]
        item = (possibles - placed).pop()
        # print(f'possibles: {possibles}')
        # print(f'2 neighbor: adding: {(x,y)} -> {item}, grid size:{len(grid)}')
        place_item((x,y), item)
        # print()
        
# _ = [print(key, grid[key]) for key in grid]
print(f'total placed: {len(placed)}, total empty: {len(empty)}')
print(f'corners: {grid[20,20]}, {grid[-20,20]}, {grid[-20,-20]}, {grid[20,-20]}')
print()

# Now scale up to the targets
TARGETS = {'1':(47,30), '2':(29,59), '3':(56,35)}
print(f'TARGETS: {TARGETS}')
print(f'flags:   {flags}')
for key in TARGETS:
    dx = TARGETS[key][0] - flags[key][0]
    dy = TARGETS[key][1] - flags[key][1]
    print(f'dx: {dx}, dy: {dy}')
new_flag = (flags['2026'][0]+dx, flags['2026'][1]+dy)
print(f'part 2: new 2026 location: {new_flag}')
