class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        s = sorted(nums)
        res = [s[0]]
        best = 1
      
        for i in range(1,len(s)):
            if s[i] == s[i-1]:
                continue
            elif s[i] == s[i-1] + 1:
                res.append(s[i])
                best = max(best, len(res))
            else:
                res = [s[i]]
    
        return best