# data = [(x[0], int(x[1:])) for x in open('inputs/input_01_test.txt','r').read().splitlines()]
# lines = open('inputs/input_05.txt','r').read().splitlines()
# lines = open('inputs/input_07.txt','r').read().split()
# nums = [int(line) for line in lines]
# _ = [print(''.join(x)) for x in grid]; print()
# grid = [list(line) for line in lines]

# %% 2026 day 7 part 1
# lines = open('inputs/input_07_test.txt','r').read().splitlines()
lines = open('inputs/input_07.txt','r').read().splitlines()
# _= [print(line) for line in lines]

# parse the input
locs = {}  # locations
for line in lines:
    parts = line.split(' is ')
    locs[parts[0]] = parts[1]
# _= [print(key, ',', locs[key]) for key in locs]

# recursive function
def where_is(ID) -> tuple[int,int]:
    if 'at' in locs[ID]:
        num_num = locs[ID][3:].split(',')
        return (int(num_num[0]), int(num_num[1]))
    elif 'from' in locs[ID]:
        parts = locs[ID].split(' from ')
        num_num = parts[0].split(',')
        return (int(num_num[0]) + where_is(parts[1])[0], int(num_num[1]) + where_is(parts[1])[1])
    else: # between 2 IDs
        parts = locs[ID].split(' and ')
        loc_1 = where_is(parts[0][8:])
        loc_2 = where_is(parts[1])
        return ((loc_1[0] + loc_2[0]) // 2, (loc_1[1] + loc_2[1]) // 2)
    
# main
location = where_is('SHOVEL')
print(f'part 1 location of SHOVEL: {location}')
