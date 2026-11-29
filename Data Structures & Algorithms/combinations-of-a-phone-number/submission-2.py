class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        keyMap = {2: 'abc', 3: 'def', 4: 'ghi', 5: 'jkl', 6: 'mno', 7 : 'pqrs', 8: 'tuv', 9: 'wxyz'}

        res = []
        def helper(l, curCombo: list):
            nonlocal res
            if len(curCombo) == len(digits) and len(curCombo) > 0:
                res.append(''.join(curCombo))

            for i in range(l, len(digits)): 
                for ch in keyMap[int(digits[i])]:
                    curCombo.append(ch)
                    helper(i + 1, curCombo)
                    curCombo.pop()
        
        helper(0, [])
        return res
