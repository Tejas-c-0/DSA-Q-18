nums = [2,3,-2,4]
def maxproduct(nums):
    current_max = nums[0]
    current_min = nums[0]
    result = nums[0]
    for num in nums[1:]:
        tempmax = max(num, current_max * num, current_min * num)
        tempmin = min(num, current_max * num, current_min * num)
        current_max = tempmax
        current_min = tempmin   
        result = max(result, current_max)
    return result
print(maxproduct(nums))