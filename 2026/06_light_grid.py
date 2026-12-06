# %% 2026 day 6 part 1
# data = [(x[0], int(x[1:])) for x in open('inputs/input_01_test.txt','r').read().splitlines()]
# lines = open('inputs/input_05.txt','r').read().splitlines()
# nums = [int(line) for line in lines]
# grid = [list(line) for line in lines]
# _ = [print(''.join(x)) for x in grid]; print()

# lines = open('inputs/input_06_test.txt','r').read().splitlines()
lines = open('inputs/input_06.txt','r').read().split()
# print(lines)

# set up the light connections dictionary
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
    # print(a[0],connections[a[0]])
# print(connections)
# _ = [print(x, connections[x]) for x in connections]

connection_counts: list[tuple[int, int]] = []
for key in connections:
    connection_counts.append((key,len(connections[key])))

print(connection_counts)
sorted_counts = sorted(connection_counts, key=lambda x: x[1])

print(len(sorted_counts), sorted_counts)
# pop off the fewest connection ID
# while len(connections) > 1:
    
#     ID,count = sorted_counts.pop(0)
#     print(ID)
#     for i in len(connections[ID])

    
