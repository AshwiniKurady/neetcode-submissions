class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        for z in range(len(nums)-2):
            storval = {}
            for y in range(z+1,len(nums)):
                tmp = - nums[z] - nums[y]
                if tmp in storval:
                    sortval = [nums[z],nums[y],tmp]
                    sortval.sort()
                    if sortval not in result:
                        result.append(sortval)
                else:
                    storval[nums[y]] = y
        return result   
            

            
        