from heapq import heappush, heappop
from math import ceil


def is_valid(m_left, c_left, M, C):
    """Check if a state is valid."""
    m_right, c_right = M - m_left, C - c_left
    if not (0 <= m_left <= M and 0 <= c_left <= C):
        return False
    if (m_left and m_left < c_left) or (m_right and m_right < c_right):
        return False
    return True


def heuristic(m_left, c_left, boat, B):
    """Estimate steps remaining."""
    return ceil((m_left + c_left) / (B - 1))


def a_star(M, C, B):
    """Perform A* search to find a valid path."""
    start = (M, C, 0)
    goal = (0, 0, 1)
    frontier = []
    heappush(frontier, (heuristic(M, C, 0, B), 0, start, []))
    visited = set()

    while frontier:
        f, g, (m, c, boat), path = heappop(frontier)

        if (m, c, boat) in visited:
            continue
        visited.add((m, c, boat))

        if (m, c, boat) == goal:
            return path + [(m, c, boat)]

        direction = -1 if boat == 0 else 1
        for m_move in range(B + 1):
            for c_move in range(B + 1):
                if 1 <= m_move + c_move <= B:
                    new_m = m + direction * m_move
                    new_c = c + direction * c_move
                    new_boat = 1 - boat
                    if is_valid(new_m, new_c, M, C):
                        new_state = (new_m, new_c, new_boat)
                        cost = g + 1
                        h = heuristic(new_m, new_c, new_boat, B)
                        heappush(frontier, (cost + h, cost, new_state, path + [(m, c, boat)]))
    return None
