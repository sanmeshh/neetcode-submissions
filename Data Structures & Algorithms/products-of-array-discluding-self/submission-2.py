class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        lst=[]
        if 0 not in nums:
            prod=1
            
            for i in nums:
                prod=prod*i
            for i in nums:
                lst.append(prod//i)
        else:
            nnums=nums.copy()
            nnums.remove(0)
          
            prod=1
            for i in nnums:
                prod=prod*i
            
            for i in nums:
                if i==0:
                    lst.append(prod)
                else:
                    lst.append(0)
        return lst
            


        