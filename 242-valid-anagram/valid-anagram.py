class Solution(object):
    def isAnagram(self, s, t):
        S="".join(sorted(s))
        T="".join(sorted(t))
        if S== T:
            return True
        else:
            return False