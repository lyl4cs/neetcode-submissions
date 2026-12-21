class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
       
        def merge(a,b):
            i,j = 0,0
            result = []

            while i < len(a) and j < len(b):
                if a[i] <= b[j]:
                    result.append(a[i])
                    i += 1
                else:
                    result.append(b[j])
                    j += 1
            
            result.extend(a[i:])
            result.extend(b[j:])
            return result
       
        def merge_sort(arr):
            if len(arr) <= 1:
                return arr
            mid = len(arr) // 2
            left = merge_sort(arr[:mid])
            right = merge_sort(arr[mid:])
            return merge(left, right)

        return merge_sort(nums)
