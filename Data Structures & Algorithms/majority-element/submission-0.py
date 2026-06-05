#using Boyer-Moore Algorithm
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 0
        res = 0
        for i in nums:
            if res == i:
                count+=1
            else:
                if count == 0:
                    res = i
                    count+=1
                else:
                    count-=1
        return res
            
