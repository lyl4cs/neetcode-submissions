class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        for i,x in enumerate(nums):
            if i > 0 and x == nums[i-1]:
                continue
            
            L,R = i + 1 , len(nums) - 1
            target = 0
            while L < R:
                if x + nums[L] + nums[R] == target:
                    result.append([x,nums[L],nums[R]])
                    R -=1
                    L +=1
                    while L < R and nums[L] == nums[L - 1]:
                        L += 1
                elif x + nums[L] + nums[R] > target:
                    R -= 1
                else:
                    L += 1
        return result

