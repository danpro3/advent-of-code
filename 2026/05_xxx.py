# %% 2026 day 5 part 1
# data = [(x[0], int(x[1:])) for x in open('inputs/input_01_test.txt','r').read().splitlines()]
# lines = open('inputs/input_05.txt','r').read().splitlines()
# nums = [int(line) for line in lines]
# grid = [list(line) for line in lines]
# _ = [print(''.join(x)) for x in grid]; print()

# lines = open('inputs/input_05_test.txt','r').read().split()
lines = open('inputs/input_05.txt','r').read().split()
# print(lines)
from itertools import combinations

# main
# triple the button options:
for i in range(len(lines)):
    lines.append(lines[i])
    lines.append(lines[i])

perms = list(combinations(lines, 3))
perms = list(dict.fromkeys(perms))
print(f'num buttons: {len(lines)}, num perms: {len(perms)}')
# print(perms)
final_displays = list()
for perm in perms:
    # print(perm)
    display = 0
    for button in perm:
        if '*' in button:
            display *= int(button[2:-1])
        elif '/' in button:
            display //= int(button[2:-1])
        elif '->' in button:
            display = int(str(display).replace(button[1],button[4]))
        elif 'oct' in button:
            display = int(oct(display)[2:])
        elif 'bksp' in button:
            if display < 10:
                display = 0
            else:
                display = int(str(display)[:-1])
        else: display = int(str(display)+button[1])
    # print(f'{display}: {perm}')
    if display not in final_displays:
        final_displays.append(display)
print(f'final diplays: {sorted(final_displays)}')
print(f'length diplays: {len(final_displays)}')
print(f'sum of diplays: {sum(final_displays)}')

# 83 displays, sum = 22307 is too low
