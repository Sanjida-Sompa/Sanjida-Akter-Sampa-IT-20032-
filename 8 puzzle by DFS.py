# 8-Puzzle DFS Solution

N = 3
goal = ((1,2,3),
        (4,5,6),
        (7,8,0))

# possible moves: left, right, up, down
row = [0, 0, -1, 1]
col = [-1, 1, 0, 0]

def is_valid(x, y):
    return 0 <= x < N and 0 <= y < N

def find_blank(state):
    for i in range(N):
        for j in range(N):
            if state[i][j] == 0:
                return i, j

def dfs(state, visited, depth, max_depth):
    if state == goal:
        print("Solution found at depth:", depth)
        return True

    if depth >= max_depth:
        return False

    visited.add(state)

    x, y = find_blank(state)

    for i in range(4):
        nx = x + row[i]
        ny = y + col[i]

        if is_valid(nx, ny):
            new_state = [list(r) for r in state]
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            new_state = tuple(tuple(r) for r in new_state)

            if new_state not in visited:
                if dfs(new_state, visited, depth + 1, max_depth):
                    return True

    return False


# Initial state
start = ((1,2,3),
         (4,5,6),
         (0,7,8))

visited = set()
dfs(start, visited, 0, 10)
