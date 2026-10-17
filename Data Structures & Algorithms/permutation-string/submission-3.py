class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1Map = Counter(s1)

        l = 0 
        r = len(s1)
        need = 0
        while r <= len(s2):
            checkMap = Counter(s2[l:r])
            print(checkMap)
            print(s1Map)
            if checkMap == s1Map:
                return True 
            l +=1
            r +=1
        return False
            
            

        