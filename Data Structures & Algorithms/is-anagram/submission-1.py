class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = {}
        t_dict = {}
        if len(s)==len(t):
            for cr1, cr2 in zip(s,t):
                if cr1 not in s_dict:
                    s_dict[cr1]= 1
                else:
                    s_dict[cr1]+=1
                if cr2 not in t_dict:
                    t_dict[cr2]= 1
                else:
                    t_dict[cr2]+=1
            print(s_dict, t_dict)
            for char in s:
                if char not in t:
                    return False
                else:
                    if s_dict[char] != t_dict[char]:
                        return False
            return True
        else:
            return False