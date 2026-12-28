class Solution:
    def twoSum(self, nums, target):
        start=0
        nexte=1
        while start<len(nums)-1:
            if nexte == len(nums):
                 start+=1
                 nexte=start+1
            elif nums[start]+nums[nexte] == target:
                 return [start,nexte]
            else:
                nexte+=1