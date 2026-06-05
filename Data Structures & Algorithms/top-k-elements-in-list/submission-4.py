# class Solution:
#     def topKFrequent(self, nums: List[int], k: int) -> List[int]:
#         element_count = {}
#         output = []
#         for each_element in nums:
#             if each_element in element_count:
#                 element_count[each_element] +=1
#             else:
#                 element_count[each_element]=1
#         #get the largest values from element_count dict
#         sorted_by_values = dict(sorted(element_count.items(), key=lambda item:item[1]))
#         print(sorted_by_values)
#         count_k = k
#         while(count_k!=0):
#             for key, val in sorted_by_values.items():
#                 if key not in output:
#                     output.append(key)
#                     count_k-=1
#         return output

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
            for i in range(1,len(num_bucket)+1):
                if i == val:
                    num_bucket[i-1].append(key)
        for i in range(len(num_bucket) - 1, -1, -1):
            for element in num_bucket[i]:
                if k > 0:
                    output.append(element)
                    k -= 1
        return output
if __name__ == "__main__":
    sol_instance = Solution()
    print(sol_instance.topKFrequent([1,2,2,3,3,3], 2))

    