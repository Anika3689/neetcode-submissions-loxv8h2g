class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])
        def dfs(i, j, wordIndex):
            if wordIndex >= len(word):
                return True
            if i < 0 or j < 0 or i >= m or j >= n:
                return False

            if board[i][j] == 'x' or board[i][j] != word[wordIndex]:
                return False
            
            cellVal = board[i][j]
            board[i][j] = 'x'
            wordIndex += 1
            pathFound = dfs(i + 1, j, wordIndex) or \
                        dfs(i, j + 1, wordIndex) or \
                        dfs(i - 1, j, wordIndex) or \
                        dfs(i, j - 1, wordIndex)
            board[i][j] = cellVal
            
            return pathFound

        
        for i in range(m):
            for j in range(n):
                if board[i][j] == word[0] and dfs(i, j, 0):
                    return True
        
        return False