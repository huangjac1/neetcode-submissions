class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        directions = [(0,1), (1,0), (-1,0), (0,-1)]
        rows, cols = len(board), len(board[0])
        visited = set()
        def bt(i,r,c):
            if i == len(word):
                return True
            if r >= rows or r < 0 or c >= cols or c < 0 or board[r][c] != word[i] or (r,c) in visited:
                return False
            
            visited.add((r,c))
            for dx,dy in directions:
                if bt(i+1,r + dx, c+dy):
                    return True
            visited.remove((r,c))
            return False
            

        
        for r in range(rows):
            for c in range(cols):
                if bt(0,r,c):
                    return True
        
        return False


