class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        directions = [(0,1), (0,-1), (1,0), (-1,0)]
        rows, cols = len(board), len(board[0])
        visited = set()

        def bt(i, r, c):
            if i == len(word):
                return True
            if r < 0 or c < 0 or r >= rows or c >= cols or (r,c) in visited or board[r][c] != word[i]:
                return False
            
            visited.add((r,c))
            
            for dx,dy in directions:
                if bt(i+1, r+dx,c +dy):
                    return True
            visited.remove((r,c))
            return False
        
        for r in range(rows):
            for c in range(cols):
                if bt(0,r,c):
                    return True
       
        return False