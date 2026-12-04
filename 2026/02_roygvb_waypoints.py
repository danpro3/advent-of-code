# %% 2026 day 2 part 1

# data = [(x[0], int(x[1:])) for x in open('inputs/input_01_test.txt','r').read().splitlines()]
# lines = open('inputs/input_02_test.txt','r').read().splitlines()
lines = open('inputs/input_02.txt','r').read().splitlines()
# nums = [int(line) for line in lines]

value = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}

def find_dist(waypts):
    dist = 0
    for i in range(1,len(waypts)):
        dx = value[waypts[i]] - value[waypts[i-1]]
        if dx <= 0:
            dx += 6
        dist += dx
    print(f'distance = {dist}')
    return dist

for line in lines:
    line = 'r'+line
    print(f'{line}')
    dist = find_dist(line)

# %% part 2

for line in lines:
    # line = 'r'+line
    mylist = list(line)
    mynewlist = ['r']  # start at r
    # print(f'{line}')
    counts = []
    counts.append(mylist.count('r'))
    counts.append(mylist.count('o'))
    counts.append(mylist.count('y'))
    counts.append(mylist.count('g'))
    counts.append(mylist.count('b'))
    counts.append(mylist.count('v'))
    print(f'counts = {counts}')

    for i in [0,5,4,3,2,1]: # look in order for r,v,b,g,y,o
        key = next((k for k, v in value.items() if v == i), None)
        # print(f'key = {key}')
        mynewlist += [key]*counts[i]
    dist = find_dist(mynewlist)
    # print(f'{"".join(mynewlist)}')
    print()

# %% Unused
# line = open('inputs/input_02.txt','r').read().strip()

# print(line)
# from collections import Counter
# cnt = Counter(line)
# print(cnt)

# pos = 0
# total = 0
# for _ in line:
#     for back in range(6):
#         c = 'roygbv'[(pos-back) % 6]
#         if cnt[c]:
#             cnt[c] -= 1
#             total += 6 - back
#             pos = 'roygbv'.index(c)
#             break

# print('total: ',total)