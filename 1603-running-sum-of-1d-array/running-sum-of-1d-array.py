class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        s=[]
        ar=0
        for i in range(len(nums)):
            ar+=nums[i]
            s.append(ar)
        return s
        