class Solution:
    def isPalindrome(self, s, l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True

    def partition(self, s: str, l: int = 0) -> List[List[str]]:
        n = len(s)
        if l == n:
            return [[]]

        res = []
        for i in range(l + 1, n + 1):
            if self.isPalindrome(s, l, i-1):
                remPartitions = self.partition(s, i)
                for part in remPartitions:
                    res.append([s[l:i]] + part)
        
        return res
    

