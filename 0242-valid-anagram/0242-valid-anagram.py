class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic, dic1 = {}, {}
        for l in s:
            if not dic.get(l):
                dic[l] = 1
            else: 
                dic[l] += 1
        for l in t:
            if not dic1.get(l):
                dic1[l] = 1
            else: 
                dic1[l] += 1
        return True if dic == dic1 else False