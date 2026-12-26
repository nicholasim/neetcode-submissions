class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # - create an empty lsit

        # - create a for loop
        # - iterate through nums array
        # - check if nums[index] is in the new list 
        # -  if it is, then true
        # - once it adds all the numbers in the new array with no duplicates return false


        check = []

        for i in range (0, len(nums)):
            if nums[i] in check:
                return True
            
            check.append(nums[i])
        
        return False