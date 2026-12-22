class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack=[]
        maps={}
        for n in nums2:
            while stack and stack[-1]<n:
                maps[stack.pop()]=n
            stack.append(n)
        result=[]
        for n in nums1:
            result.append(maps.get(n,-1))
        return result