class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        visited = set()

        def dfs(r,c,i):
            #if i which character we're currently looking for in word
            if i == len(word):
                return True
            #if we're out of bounds or we already visited or the current point is not what character we're looking for return 
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or (r,c) in visited or word[i] != board[r][c]: 
                return False

            visited.add((r,c))
            #we check all directions because we just need to find one path that gives us the word
            res = (dfs(r + 1, c, i + 1) or
                   dfs(r - 1, c, i + 1) or
                   dfs(r, c + 1, i + 1) or
                   dfs(r, c - 1, i + 1))
            #we remove current point from visited so we can reuse it for other paths if this one didnt work out
            visited.remove((r,c))
            return res
        #visit every point in the grid to check starting points
        for r in range(ROWS):
            for c in range(COLS):
                #recursively call dfs to check if (r,c) is ever the first letter of word and we go from there
                if dfs(r,c,0):
                    return True

        return False
