# Time complexity O(m * n)
# Space complexity O(M * n)

from typing import List

def num_islands(grid: List[List[str]]) -> int:
    if not grid:
        return 0
    ans = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col] == "1":
                dfs(grid, row, col)
                ans += 1
    return ans

def dfs(grid: List[List[str]], row: int, col: int):
    if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]) or grid[row][col] != "1":
        return
    grid[row][col] = "0"
    dfs(grid, row + 1, col)
    dfs(grid, row - 1, col)
    dfs(grid, row, col + 1)
    dfs(grid, row, col - 1)

grid1 = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]

grid2 = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]

print(num_islands(grid1))
print(num_islands(grid2))