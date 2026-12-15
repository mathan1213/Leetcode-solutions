class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        total=0
        for i in sentences:
            arr=i.split()
            if len(arr) > total:
                total=len(arr)
        return total

