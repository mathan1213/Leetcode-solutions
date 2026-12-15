class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        total=0
        for i in sentences:
            s=[]
            s=i.split(" ")
            sum=len(s)
            if sum > total:
                total=sum
        return total