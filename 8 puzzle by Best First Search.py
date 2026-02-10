import heapq

N = 3

GOAL = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0)
)

# possible moves
row = [0, 0, -1, 1]
col = [-1, 1, 0, 0]


def is_goal(state):
    return state == GOAL


def find_blank(state):
    for i in range(N):
        for j in range(N):
            if state[i][j] == 0:
                return i, j


def is_valid(x, y):
    return 0 <= x < N and 0 <= y < N


# heuristic: number of misplaced tiles
def heuristic(state):
    h = 0
    for i in range(N):
        for j in range(N):
            if state[i][j] != 0 and state[i][j] != GOAL[i][j]:
                h += 1
    return h


def best_first(start):
    pq = []                     # priority queue (h, state)
    visited = set()

    heapq.heappush(pq, (heuristic(start), start))
    visited.add(start)

    while pq:
        h, state = heapq.heappop(pq)

        if is_goal(state):
            print("Goal reached using Best-First Search")
            return True

        x, y = find_blank(state)

        for i in range(4):
            nx = x + row[i]
            ny = y + col[i]

            if is_valid(nx, ny):
                new_state = [list(r) for r in state]
                new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
                new_state = tuple(tuple(r) for r in new_state)

                if new_state not in visited:
                    visited.add(new_state)
                    heapq.heappush(pq, (heuristic(new_state), new_state))

    print("No solution found")
    return False


# -------- MAIN --------
start_state = (
    (1, 2, 3),
    (4, 0, 6),
    (7, 5, 8)
)

best_first(start_state)
