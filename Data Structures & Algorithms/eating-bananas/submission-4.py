class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        bananas=sum(piles)
        if bananas<=h:#avg cannot be zero right...
            avg=1
        else:
            avg=bananas//h 

        l=avg#min itna bananas toh we need to eat in hour 
        r=max(piles)

        res=r
        while l<=r:
            k=(l+r)//2
            totaltime=0
            for i in piles:
        
                totaltime+=math.ceil(float(i)/k)
                #we are writing the above line cuz if the bananas are left still it would take an hour
                #you can dry run the above line to understand

            if totaltime<=h:
                res=k
                r=k-1
            else:
                l=k+1
        return res

        








        