class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        directions = [(0,1),(0,-1),(-1,0),(1,0)]
        rows, cols = len(board), len(board[0])
        visited = set()
        def bt(r,c,i):
            if i == len(word):
                return True
            if r < 0 or r >= rows or c < 0 or c >= cols or word[i] != board[r][c] or (r,c) in visited:
                return False
            
            visited.add((r,c))
            for dr,dc in directions:
                if bt(r+dr,c+dc, i+1):
                    return True
            visited.remove((r,c))
            return False
        
        for r in range(rows):
            for c in range(cols):
                if bt(r,c,0):
                    return True
        
        return False
            