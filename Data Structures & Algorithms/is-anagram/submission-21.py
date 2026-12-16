class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import defaultdict
        counts = defaultdict(int)

        if len(s) != len(t):
            return False

        for x in s:
            counts[x] +=1
        for x in t:
            counts[x] -=1
        
        for value in counts.values():
            if value != 0:
                return False
        return True
    