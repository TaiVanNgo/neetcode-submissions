class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        mid = (l+r)//2
        while l <= r:
            if target < nums[mid]:
                r = mid - 1
            elif target > nums[mid]:
                l = mid + 1
            else:  # target == nums[mid]
                return mid
            
            mid = (l+r)//2

        return mid + 1
