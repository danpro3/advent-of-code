# %% 2026 day 3 part 1
lines = open('inputs/input_03_test.txt','r').read().splitlines()
# lines = open('inputs/input_03.txt','r').read().splitlines()
# data = [(x[0], int(x[1:])) for x in open('inputs/input_01_test.txt','r').read().splitlines()]
# nums = [int(line) for line in lines]
grid = [list(line) for line in lines]
# _ = [print(''.join(x)) for x in grid]

# build a list of tree locations
rows = len(lines); cols = len(lines[0])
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

