# Time complexity O(m * n * 4 power l) l: length of word
# Space complexity O(l)

def word_search(board: list[list[str]], word: str) -> bool:
    rows, cols = len(board), len(board[0])

    def backtracking(row: int, col: int, k: int) -> bool:
        if k == len(word):
            return True
        if row < 0 or row >= rows or col < 0 or col >= cols or board[row][col] != word[k]:
            return False
        temp = board[row][col]
        board[row][col] = "#"

        if backtracking(row + 1, col, k + 1) or backtracking(row - 1, col, k + 1) or backtracking(row, col + 1, k + 1) or backtracking(row, col - 1, k + 1):
            return True
        board[row][col] = temp
        return False

    for row in range(rows):
        for col in range(cols):
            if backtracking(row, col, 0):
                return True
    return False

print(word_search([["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], "ABCCED"))
print(word_search([["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], "SEE"))