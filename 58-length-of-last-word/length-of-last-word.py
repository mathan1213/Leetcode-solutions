class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        c=s.split()
        s=c[-1]
        return len(s)
