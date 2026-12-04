# %% 2026 day 4 part 1
# data = [(x[0], int(x[1:])) for x in open('inputs/input_01_test.txt','r').read().splitlines()]
# nums = [int(line) for line in lines]
lines = open('inputs/input_04_test.txt','r').read().splitlines()
# lines = open('inputs/input_04.txt','r').read().splitlines()
# grid = [list(line) for line in lines]
# _ = [print(''.join(x)) for x in grid]; print()

def is_allowed(group,snippet):
    for i in range(len(snippet)):
        if group[i] == '?' or snippet[i] == '?':
            continue
        if group[i] != snippet[i]:
            return False
    return True

total_instructions = 0
for line in lines:
    print(line)
    n = 0
    done_with_line = False
    while not done_with_line:
        n += 1
        idx = 0
        group = line[0:n]
        print(group)
        done_w_group = False
        while done_w_group:
            idx += n
            if not is_allowed(group,line[idx:min(idx+n,len(line))]):
                done_w_group = True
            elif idx >= len(line):
                total_instructions += n
                done_with_line = True
    print(f'group: {group}')
    print(f'total part 1: {total_instructions}'); print()

            


