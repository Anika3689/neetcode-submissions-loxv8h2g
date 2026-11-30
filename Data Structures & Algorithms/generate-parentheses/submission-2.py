class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []
        def helper(curCombo, nOpen, nClose):
            nonlocal res
            if nOpen == nClose == n:
                res.append(''.join(curCombo))
                return
            
            if nOpen < n:
                curCombo.append('(')
                helper(curCombo, nOpen + 1, nClose)
                curCombo.pop()
            if nClose < nOpen:
                curCombo.append(')')
                helper(curCombo, nOpen, nClose + 1)
                curCombo.pop()
        
        helper([], 0, 0)
        return res