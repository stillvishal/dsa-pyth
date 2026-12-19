def threeSum(nums):
    nums.sort()
    triplets = []
    for i in range(len(nums)):
        target = -nums[i]
        left = i + 1
        right = len(nums)-1
        if i>0 and nums[i] == nums[i-1]:
            continue
        while left < right:
            total = nums[left] + nums[right]
            if target < total:
                right = right - 1
            elif target > total:
                left = left + 1
            else:
                triplets.append([nums[i],nums[left],nums[right]])
                left = left + 1
                right = right -1
                while left < right and nums[left] == nums[left-1]:
                    left = left + 1

    return triplets



