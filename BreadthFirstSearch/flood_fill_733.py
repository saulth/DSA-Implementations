# Time complexity O(m * n)
# Space complexity O(m * n)

from collections import deque

def flood_fill(image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
    target = image[sr][sc]

    if color == target:
        return image

    m, n = len(image), len(image[0])
    queue = deque([(sr, sc)])
    image[sr][sc] = color
    directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]

    while queue:
        y, x = queue.popleft()
        for dy, dx in directions:
            ny, nx = y + dy, x + dx
            if 0 <= ny < m and 0 <= nx < n and image[ny][nx] == target:
                image[ny][nx] = color
                queue.append((ny, nx))
    return image


print(flood_fill([[1,1,1],[1,1,0],[1,0,1]], 1, 1, 2))
print(flood_fill([[0,0,0],[0,0,0]], 0, 0, 0))