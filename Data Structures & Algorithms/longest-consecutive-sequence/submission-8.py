class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sett = set(nums)
        longest = 0

        for x in sett:
            if (x - 1) not in sett:
                length = 0
                while (x + length) in sett:
                    length += 1
                    longest = max(longest,length)
        return longest