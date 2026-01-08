# %% part 1
import matplotlib.pylab as plt
lines = open('inputs/input_12_test.txt','r').read().split('\n\n')
# lines = open('inputs/input_12.txt','r').read().split('\n\n')
print(f"number of lines = {len(lines)}")
# print(lines)

P: dict[int,set[tuple[int, int]]] = {} # dictionary of presents
for i,line in enumerate(lines[:6]):
    piece = int(lines[i][0])
    P[piece] = set()
    y = 2
    for L,mystr in enumerate(line.split('\n')[1:]):
        # print(mystr)
        for x in range(3):
            if mystr[x] == '#':
                P[piece].add((x,y))
        y -= 1
for key, value in P.items():
    print(f"{key}: {value}")

trees = [] # list of trees with grid size and list of required presents
for line in lines[6].split('\n'):
    # print(line.split(' ')[0][:-1])
    tree = {}
    tree['XY'] = [int(x) for x in line.split(' ')[0][:-1].split('x')]
    tree['piece_list'] = [int(x) for x in line.split(' ')[1:]]
    trees.append(tree)
_ = [print(x) for x in trees]

def print_grid(coords):
    Xs,Ys = map(list, zip(*coords))
    ax.xaxis.get_major_locator().set_params()
    ax.yaxis.get_major_locator().set_params()
    plt.plot(Xs,Ys,'s')
    return

def move(piece:set[tuple[int, int]], dir) -> set[tuple[int, int]]: # piece = list of coords, dir = (-1,0), ...
    return {(x+dir[0], y+dir[1]) for (x,y) in piece}

def flip(piece:set[tuple[int, int]],f) -> set[tuple[int, int]]: # piece = list of coords, flip horizontally, f = 0,1
    if f == 1:
        return {(2-x, y) for (x,y) in piece}
    else:
        return piece

def rot(piece:set[tuple[int, int]],dir) -> set[tuple[int, int]]: # dir = +1 for CCW, -1 for CW
    CCW = {(0,0):(2,0), (1,0):(2,1), (2,0):(2,2),\
           (0,1):(1,0), (1,1):(1,1), (2,1):(1,2),\
           (0,2):(0,0), (1,2):(0,1), (2,2):(0,2)}
    return {CCW[xy] for xy in piece}

# %% 
def mini_BFS(layout: set) -> int:
    dirs = [(1,0),(0,1),(-1,0),(0,-1)]
    quickvisited: set[tuple[int, int]] = set()
    mini_todo: list[tuple[int, int]] = [(Xlim-1,Ylim-1)]
    while mini_todo:
        x,y = mini_todo.pop()
        if (x,y) in quickvisited:
            continue
        quickvisited.add((x,y))
        for dir in dirs:
            if x+dir[0] >= 0 and x+dir[0] < Xlim\
            and y+dir[1] >= 0 and y+dir[1] < Ylim\
            and (x+dir[0],y+dir[1]) not in layout:
                mini_todo.append((x+dir[0],y+dir[1]))
    return len(quickvisited)


def BFS(piece_pile: tuple[int]):
    # visited: set[tuple[tuple[tuple[int, int], ...], int, tuple[tuple[int, int], ...]]] = set()
    visited: set[tuple[tuple[tuple[int, int],...],tuple[int]]] = set()
    todo: list[tuple[set, tuple]] = []
    layout: set[tuple[int, int]] = set()
    # add all the piece types to the first corner, all orientations with an empty layout
    for i,n in enumerate(piece_pile):
        if n == 0:
            continue
        new_piece_pile = list(piece_pile).copy()
        new_piece_pile[i] -= 1
        # every rotaion
        for r in range(4):
            # every flip
            for f in range(2):
                new_piece = flip(P[i],f)
                new_piece = rot(new_piece,r)
                todo.append((layout.union(new_piece), tuple(new_piece_pile)))
    
    print(f'len layout: {len(layout)}, len todo: {len(todo)}')
    counter = 0
    available_area = 0
    while todo:
        if counter % 10000 == 0:
            print(f'counter: {counter}, pile: {sum(piece_pile)}, len layout: {len(layout)}, len todo: {len(todo)}')
        counter += 1
        # _=[print(x) for x in todo]
        layout, piece_pile = todo.pop(-1)
        # print(f'pop. counter: {counter}, pile: {sum(piece_pile)}, len layout: {len(layout)}, len todo: {len(todo)}')
        # if counter == 239:
        #     print(f'counter: {counter}, cnt: {cnt}, len layout: {len(layout)}, len todo: {len(todo)}')

        # if cnt == 2:
        #     print(f'counter: {counter}, cnt: {cnt}, len layout: {len(layout)}, len todo: {len(todo)}')
        #     break

        # check the cache
        # if (tuple(sorted(layout)), cnt, tuple(sorted(this_piece))) in visited:
        #     continue
        # else:
        #     visited.add((tuple(sorted(layout)), cnt, tuple(sorted(this_piece))))           
        
        if (tuple(sorted(layout)), piece_pile) in visited:
            continue
        else:
            visited.add((tuple(sorted(layout)), piece_pile))

        # check the available area
        # print(f'len layout: {len(layout)}')
        still_needed_area = 0
        for i in range(len(piece_pile)):
            still_needed_area += piece_pile[i]*len(P[i])
        available_area = mini_BFS(layout)
        # print(f'available area: {available_area}')
        if available_area < still_needed_area:
            continue
        
        # check for done
        if sum(piece_pile) == 0:
            print('done')
            return layout, piece_pile, True, available_area

        # print(f'len todo: {len(todo)}, current cnt: {cnt}')
        # place it and add the new piece
    

        for i,n in enumerate(piece_pile):
            if n == 0:
                continue
            new_piece_pile = list(piece_pile).copy()
            new_piece_pile[i] -= 1

            Xmax = max([t[0] for t in layout])
            Ymax = max([t[1] for t in layout])

            for dx in range(min(Xmax+2,Xlim-2)):
                for dy in range(min(Ymax+2,Ylim-2)):
                    # every rotaion
                    for r in range(4):
                        # every flip
                        for f in range(2):
                            new_piece = flip(P[i],f)
                            new_piece = rot(new_piece,r)
                            new_piece = move(new_piece,(dx,dy))
                            
                            # check for fit
                            if any(coord in layout for coord in new_piece):
                                continue
                            todo.append((layout.union(new_piece), tuple(new_piece_pile)))
                            # print(f'len layout: {len(layout)}, len todo: {len(todo)}')
    print(f'counter: {counter}, len layout: {len(layout)}, len todo: {len(todo)}, piece_pile: {piece_pile}')
    return layout, piece_pile, False, available_area

for tree in [trees[1]]:
    print(tree)
    Xlim = tree['XY'][0]
    Ylim = tree['XY'][1]
    piece_pile = tree['piece_list']
    print(f'piece_pile: {piece_pile}')
    needed_area = 0
    for i in range(len(piece_pile)):
        needed_area += piece_pile[i]*len(P[i])
    # Xlim = 5; Ylim = 4
    print(f'board: {Xlim} x {Ylim}, needed area: {needed_area}')
    all_spots: set[tuple[int, int]] = set([(x,y) for x in range(Xlim) for y in range(Ylim)])
    
    # check all the pieces
    layout, piece_pile, can_fit, available_area = BFS(piece_pile)

    print(f'len layout: {len(layout)}, pop: {sum(piece_pile)}, can fit: {can_fit}, available area: {available_area}')

    available_area = mini_BFS(layout)
    print(f'available area: {available_area}')
 
    ax = plt.figure().gca()
    print_grid(layout)
    plt.xlim(-.3,Xlim-1+.3)
    plt.ylim(-.3,Ylim-1+.3)
    ax.set_aspect('equal')
    plt.show()

    
