class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        m=""
        for i in range(len(digits)):
            m=m+str(digits[i])
        s=int(m)+1
        arr=[int(i) for i in str(s)]
        return arr

