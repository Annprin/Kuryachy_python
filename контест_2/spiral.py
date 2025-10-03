def right(arr, N, state):
    for _ in range(N):
        arr[state[0]][state[1]] = state[2]
        state[2] += 1
        state[2] %= 10
        state[1] += 1
    state[1] -= 1
    state[0] += 1

def down(arr, M, state):
    for _ in range(M):
        arr[state[0]][state[1]] = state[2]
        state[2] += 1
        state[2] %= 10
        state[0] += 1
    state[0] -= 1
    state[1] -= 1

def left(arr, N, state):
    for _ in range(N):
        arr[state[0]][state[1]] = state[2]
        state[2] += 1
        state[2] %= 10
        state[1] -= 1
    state[1] += 1
    state[0] -= 1

def up(arr, M, state):
    for _ in range(M):
        arr[state[0]][state[1]] = state[2]
        state[2] += 1
        state[2] %= 10
        state[0] -= 1
    state[0] += 1
    state[1] += 1

def if_exit(NM, ind):
    NM[ind] -= 1
    end = False
    if not (NM[0] and NM[1]):
        end = True
    return end

s = input()
N, M = eval(s)
arr = [[0 for _ in range(N)] for _ in range(M)]
now = 0
i, j = 0, 0
state = [0, 0, 0] # i, j, now
NM = [N, M]
while(NM[0] and NM[1]):
    right(arr, NM[0], state)
    ind = 1
    if(if_exit(NM, ind)):
        break
    
    ind = 0
    down(arr, NM[1], state)
    if(if_exit(NM, ind)):
        break
    
    ind = 1
    left(arr, NM[0], state)
    if(if_exit(NM, ind)):
        break
    
    ind = 0
    up(arr, NM[1], state)
    if(if_exit(NM, ind)):
        break

for row in arr:
    for element in row:
        print(element, end=" ")
    print() 