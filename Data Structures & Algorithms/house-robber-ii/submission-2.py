class Solution:
    def houserob(self,arr):
        self.arr=arr
        cache={}
        n=len(self.arr)
        def dfs(i):
            if i>=n:
                return 0
            if i in cache:
                return cache[i]
            
            cache[i]=max(self.arr[i]+dfs(i+2),dfs(i+1))
            return cache[i]
        return dfs(0)

    def rob(self, nums: List[int]) -> int:
        if len(nums)<2:
            return nums[0]

        res=max(self.houserob(nums[1:]),self.houserob(nums[:-1]))
        
        return res
        
        