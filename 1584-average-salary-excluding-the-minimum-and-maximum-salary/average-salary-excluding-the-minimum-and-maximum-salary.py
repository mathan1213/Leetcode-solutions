class Solution:
    def average(self, salary: list[int]) -> float:
        c=[]
        for i in range(len(salary)):
            if salary[i]== min(salary) or salary[i] == max(salary):
                continue
            else:
                c.append(salary[i])
        summ=len(c)
        return sum(c) / summ