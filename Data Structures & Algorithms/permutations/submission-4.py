class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []
        indices = [False] * n
        
        def helper(curPerm: list, indices: list):
            done = True
            for i in range(n):
                if indices[i]:
                    continue

                done = False
                curPerm.append(nums[i])
                indices[i] = True
                helper(curPerm, indices)
                indices[i] = False
                curPerm.pop()
            
            if done:
                res.append(curPerm.copy())

        curPerm = []
        helper(curPerm, indices)
        return res
