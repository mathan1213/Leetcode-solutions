class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        for i in range(len(haystack)):
            c=0
            for j in range(len(needle)):
                if i+j < len(haystack) and haystack[i+j]==needle[j]:
                    c+=1
            if c==len(needle):
                return i
        return -1
            
                