class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        nRows = len(matrix)
        nCols = len(matrix[0])
        res = []

        tR = 0
        bR = nRows - 1
        lC = 0
        rC = nCols - 1

        while tR <= bR and lC <= rC:
            for c in range(lC, rC + 1):
                res.append(matrix[tR][c])

            if tR == bR:
                break
            for r in range(tR + 1, bR + 1):
                res.append(matrix[r][rC])

            for c in range(rC - 1, lC - 1, -1):
                res.append(matrix[bR][c])
                
            if lC == rC:
                break
            for r in range(bR - 1, tR, -1):
                res.append(matrix[r][lC])

            tR += 1 
            bR -= 1 
            lC += 1 
            rC -= 1 
        
        return res