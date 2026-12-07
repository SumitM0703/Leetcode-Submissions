class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        ans = []
        map = {}
        n = len(nums)
        for i in range(n):
            required = target - nums[i]
            if required in map:
                return [i,map[required]]
            map[nums[i]]=i
        