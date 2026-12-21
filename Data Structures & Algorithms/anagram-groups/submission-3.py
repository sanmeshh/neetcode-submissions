class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        res=[]
        hmap={}

        for word in strs:
         
            nword=sorted(word)
            
            nword="".join(nword)
            
            hmap.setdefault(nword,[]).append(word)
        
        for lst in hmap.values():
            res.append(list(lst))
        return res
        
        

            














        



            
        









        