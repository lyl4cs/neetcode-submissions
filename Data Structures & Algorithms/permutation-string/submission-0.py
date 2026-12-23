class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        from collections import defaultdict
        s1Count = defaultdict(int)
        size = len(s1) 
        start = 0
        for x in s1:
            s1Count[x] +=1
        
        for start in range(len(s2)):
            s2Count = defaultdict(int)
            window = s2[start:size]
            for x in window:
                s2Count[x] += 1
            if s1Count == s2Count:
                return True
            else:
                start += 1
                size += 1
        return False





       
        
  
        


    
