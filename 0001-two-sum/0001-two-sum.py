class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        checked={}
        for i,val in enumerate(nums):
            x=target-val
            if x in checked:
                return [checked[x],i]
            else:
                checked[val]=i