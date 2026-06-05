class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * len(nums)
        print(output)
        prefix = 1
        postfix = 1

        i=0
        while i<=len(nums)-1:
            output[i] = prefix
            prefix = nums[i]*prefix
            i+=1
        
        i = len(nums) - 1
        while i>=0:
            output[i] = output[i]*postfix
            postfix = nums[i]*postfix
            i-=1
        
        return output
