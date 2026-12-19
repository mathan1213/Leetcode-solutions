class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        c=0
        m=0
        for i in range(len(word)):
            if ord(word[i]) >= 65 and ord(word[i]) <=90:
                c+=1
            elif ord(word[i]) >96 and ord(word[i]) <=122:
                m+=1
        if c==len(word) or m ==len(word):
            return True
        elif c == 1 and ord(word[0]) >= 65 and ord(word[0]) <= 90:
            return True
        else:
            return False