class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n,m = len(board), len(board[0])
        rows = defaultdict(set)
        cols = defaultdict(set)
        subs = defaultdict(set)

        for i in range(n):
            for j in range(m):
                if board[i][j] == '.':
                    continue
                if board[i][j] not in rows[i] and board[i][j] not in cols[j] and board[i][j] not in subs[(i//3,j//3)]:
                    rows[i].add(board[i][j])
                    cols[j].add(board[i][j])
                    subs[(i//3,j//3)].add(board[i][j])
                
                else:
                    return False
        
        return True
