class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}  # Dictionary to store {value: index}
        
        for i in range(len(nums)):  
            complement = target - nums[i]
            if complement in seen:
                return [seen[complement], i]  # Found the solution
            seen[nums[i]] = i  # Store the index of the current number
            
        return []  # No solution found