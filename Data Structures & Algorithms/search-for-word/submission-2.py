class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows,cols = len(board),len(board[0])
        visited = set()
        def dfs(i,j,w ):
            if w == len(word):
                return True
            if i < 0 or j < 0 or i >= rows or j >= cols or board[i][j] != word[w] or (i,j) in visited:
                return False
            visited.add((i,j))
            res = dfs(i+1,j,w+1) or dfs(i,j+1,w+1) or dfs(i-1,j,w+1) or dfs(i,j-1,w+1)
            visited.remove((i,j))
            return res

        for r in range(rows):
            for c in range(cols):
                if dfs(r,c,0):
                    return True

        return False