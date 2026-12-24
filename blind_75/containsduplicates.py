# class Solution():
#     def containsDuplicate(self, nums):
#         left = 0
#         right = len(nums)-1
#         nums.sort()
#         while left < right:
#             if nums[left] == nums[right]:
#                 return True
#             if nums[right]>nums[left]:
#                 left = left + 1
#             elif nums[left]<nums[right]:
#                 left = left + 1

#         return False


            
class Solution():
    def containsDuplicate(self, nums):
        nums.sort()
        for i in range(len(nums)-1):
            if nums[i] == nums[i+1]:
                return True
        return False

ob1 = Solution()
a = ob1.containsDuplicate([1,2,3,4])
print(a)



class Solution:
    def containsDuplicate(self, nums):
        return len(nums) != len(set(nums))