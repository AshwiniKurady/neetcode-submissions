# Using Inverse Bucket Sort
class Solution:
    def topKFrequent(self, nums, k):
        output = []
        nums_dict ={}
        for i in range(0, len(nums)):
            if nums[i] in nums_dict:
                nums_dict[nums[i]]+=1
            else:
                nums_dict[nums[i]]=1
    
        num_bucket = [[] for _ in range(1,len(nums)+1)]
        for key, val in nums_dict.items():
            num_bucket[val-1].append(key)
        for i in range(len(num_bucket) - 1, -1, -1):
            for element in num_bucket[i]:
                if k > 0:
                    output.append(element)
                    k -= 1
        return output
if __name__ == "__main__":
    sol_instance = Solution()
    print(sol_instance.topKFrequent([1,2,2,3,3,3], 2))

    