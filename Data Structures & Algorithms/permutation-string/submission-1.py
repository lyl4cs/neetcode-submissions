class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        from collections import defaultdict
        s1Count = defaultdict(int)
        end = len(s1) 
        for x in s1:
            s1Count[x] +=1
        
        for start in range(len(s2)):
            s2Count = defaultdict(int)
            window = s2[start:end]
            for x in window:
                s2Count[x] += 1
            if s1Count == s2Count:
                return True
            else:
                end += 1
        return False





       
        
  
        


    
