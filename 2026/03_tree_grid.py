# data = [(x[0], int(x[1:])) for x in open('inputs/input_01_test.txt','r').read().splitlines()]
# nums = [int(line) for line in lines]
# lines = open('inputs/input_03_test.txt','r').read().splitlines()
# %% 2026 day 3 part 1
lines = open('inputs/input_03.txt','r').read().splitlines()
grid = [list(line) for line in lines]
# _ = [print(''.join(x)) for x in grid]; print()

# build a list of tree locations
rows = len(lines); cols = len(lines[0])
print(f'rows = {rows}, cols = {cols}')
trees = list()
for r in range(rows):
    for c in range(cols):
        if grid[r][c] == '#':
            trees.append((r,c))
# print(trees)

square_count = 0
for tree in trees:
    maxsize = min(rows-tree[0],cols-tree[1])-1 # how big can we search?
    # print(maxsize)
    for z in range(1,maxsize+1):
        possibles = [(tree[0]+z,tree[1]), (tree[0],tree[1]+z), (tree[0]+z,tree[1]+z)]
        # print(possibles)
        if all(item in trees for item in possibles):
            square_count += 1  # True
print(f'part 1: {square_count}')

# %% part 2
from itertools import combinations
# Generate combinations of 2 tuples
combos = list(combinations(trees, 2))
# print(combos)

total_part1 = 0
total_part2 = 0
for combo in combos:
    # print(combo)
    if combo[0][0] < combo[1][0]:  # establish which point is on top
        p1 = combo[0]; p2 = combo[1]
    elif combo[0][0] > combo[1][0]:
        p1 = combo[1]; p2 = combo[0]
    else: continue
    if p2[1] < p1[1]: continue # remove duplicate possibilities
    # locate the 2 ghost points to the right
    p3 = (p1[0] - p2[1] + p1[1], p1[1] + p2[0] - p1[0])
    p4 = (p2[0] - p2[1] + p1[1], p2[1] + p2[0] - p1[0])
    if all(item in trees for item in [p3,p4]):
        if p1[1] == p2[1]:
            total_part1 += 1  # each successful combo will be counted
        total_part2 += 1  # each successful combo will be counted
    # print(f'{combo}, {p1}, {p2}, {p3}, {p4}, total 1: {total_part1}, total 2: {total_part2}')
print(f'total part 1 = {total_part1}')
print(f'total part 2 = {total_part2}')


