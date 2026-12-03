# %% 2026 Day 2 part 1

# data = [(x[0], int(x[1:])) for x in open('inputs/input_01_test.txt','r').read().splitlines()]
# lines = open('inputs/input_01_test.txt','r').read().splitlines()
lines = open('inputs/input_01.txt','r').read().splitlines()
IDs = [int(line) for line in lines]

counted = list()
for ID in IDs:
    cnt = IDs.count(ID)
    if (ID,cnt) in counted:
        continue
    else:
        counted.append((ID,cnt))
IDsorted = sorted(counted, key=lambda x: x[1], reverse = True)

# print(f'counted = {counted}')
prod = 1
for i in range(3):
    prod *= IDsorted[i][0]
print(f'product = {prod}')    

# %%
# part 2
IDsorted = sorted(counted, key=lambda x: x[1], reverse = False)

# print(f'counted = {counted}')
prod = 1
for i in range(3):
    prod *= IDsorted[i][0]
print(f'product = {prod}')    
