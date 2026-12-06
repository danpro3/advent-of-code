# data = [(x[0], int(x[1:])) for x in open('inputs/input_01_test.txt','r').read().splitlines()]
# lines = open('inputs/input_05.txt','r').read().splitlines()
# nums = [int(line) for line in lines]
# grid = [list(line) for line in lines]
# _ = [print(''.join(x)) for x in grid]; print()

# %% 2026 day 5 part 1
# lines = open('inputs/input_05_test.txt','r').read().split()
lines = open('inputs/input_05.txt','r').read().split()
# print(lines)
from itertools import permutations

# triple the button options:
for i in range(len(lines)):
    lines.append(lines[i])
    lines.append(lines[i])

perms = list(permutations(lines, 3))
perms = list(dict.fromkeys(perms))  # distinct possibilities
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
print(f'sum of diplays part 1: {sum(final_displays)}')

# %% part 2
# buttons = open('inputs/input_05_test.txt','r').read().split()
buttons = open('inputs/input_05.txt','r').read().split()

def compute_button(display,button):
    if '*' in button:
        new_display = display * int(button[2:-1])
        if new_display < 10000:
            return new_display
        else: return display
    elif '/' in button:
        return int(display // int(button[2:-1]))
    elif '->' in button:
        return int(str(display).replace(button[1],button[4]))
    elif 'oct' in button:
        octal_num = int(oct(display)[2:])
        if octal_num < 10000:
            return octal_num
        else: return display
    elif 'bksp' in button:
        if display < 10:
            return 0
        else:
            return int(str(display)[:-1])
    elif display < 1000:  # buttom must be [A]: append to end
        return int(str(display)+button[1])
    else: return display

def push_buttons(todo):
    display = todo.pop(-1)
    # print(f'len todo: {len(todo)}, disp: {display}, size cache: {len(cache)}')
    if display in cache:
        return
    else:
        cache.add(display)
        for button in buttons:
            new_display = compute_button(display,button)
            todo.append(new_display)

# main
cache = set() # all the display possibilities
todo = [0] # start with display: 0
while len(todo) > 0:
    push_buttons(todo)
print(f'length cache: {len(cache)}')
print(f'total part 2: {sum(cache)}')
