class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda interval: interval[0])
        prevEnd = intervals[0][1]
        minRemove = 0
        for i in range(1, len(intervals)):
            curStart, curEnd = intervals[i]
            # if current interval overlaps with last kept one
            if curStart < prevEnd:
                minRemove += 1
                prevEnd = min(curEnd, prevEnd) # 2
            else:
                prevEnd = curEnd
        
        return minRemove
