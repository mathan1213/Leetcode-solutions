class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        s=""
        for i in range(len(word1)):
            for j in range(len(word2)):
                if i==j:
                    s=s+word1[i]+word2[j]
        if len(word1) > len(word2):
            s=s+word1[len(word2)::]
        else:
            s=s+word2[len(word1)::]
        return s
            