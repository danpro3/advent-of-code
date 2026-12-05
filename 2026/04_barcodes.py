# %% 2026 day 4 part 1
# data = [(x[0], int(x[1:])) for x in open('inputs/input_01_test.txt','r').read().splitlines()]
# nums = [int(line) for line in lines]
# grid = [list(line) for line in lines]
# _ = [print(''.join(x)) for x in grid]; print()
# lines = open('inputs/input_04_test.txt','r').read().splitlines()
lines = open('inputs/input_04.txt','r').read().splitlines()

def group_check(group,line):
    idx = 0
    while idx < len(line):
        for i in range(len(group)):
        # range(idx,min(idx+n,len(line))):
            if idx+i == len(line):
                return True
            # print(f'i: {i}, idx: {idx}, group: {group}, group[i]: {group[i]}, line[i]: {line[idx+i]}')
            if line[idx+i] == '?':
                continue
            elif group[i] == '?' and line[idx+i] != '?':
                # print(f'make {group[i]} into {line[idx+i]}')
                char_list = list(group)
                char_list[i] = line[idx+i]
                group = "".join(char_list)
            elif group[i] != line[idx+i]:
                return False
            # elif group[i] == '?' or line[idx+i] == '?':
            #     continue
        idx += n
    return True

total_instructions = 0
for line in lines:
    # print(line)
    n = 0
    done_with_line = False
    while not done_with_line:
        n += 1
        group = line[0:n]
        # print(group)
        if group_check(group,line):
            done_with_line = True
            total_instructions += n
# print(f'group: {group}')
print(f'total part 1: {total_instructions}'); print()

# %% part 2
            
# line = open('inputs/input_04_test2.txt','r').read().splitlines()
line = open('inputs/input_04.txt','r').read().splitlines()
line = ''.join(line)
# print(line)

n = 0
done_with_line = False
while not done_with_line:
    n += 1
    group = line[0:n]
    # print(group)
    if group_check(group,line):
        done_with_line = True
# print(f'group: {group}')
print(f'total part 2: {n}'); print()

