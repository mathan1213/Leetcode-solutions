class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        pr=1
        sum=0
        while(n>0):
            last=n%10
            pr*=last
            sum+=last
            n//=10
        return pr-sum