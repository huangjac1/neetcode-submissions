class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        visited = set()

        def dfs(i,j,w): # i,j coordinates of board i is number of characters in words we found so far
            if w == len(word):
                return True
            if i < 0 or j < 0 or i >= rows or j >= cols or (i,j) in visited or word[w] != board[i][j]:
                return False
            visited.add((i,j))    
            res = dfs(i+1,j,w+1) or dfs(i,j+1,w+1) or dfs(i-1,j,w+1) or dfs(i,j-1,w+1)
            visited.remove((i,j))
            return res

        for i in range(rows):
            for j in range(cols):
                if dfs(i,j,0):
                    return True
        return False