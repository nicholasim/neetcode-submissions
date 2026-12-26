class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # Create an array that is double the length of the array in the parameter
        # 

        ans = []

        for i in range(2):
            for num in nums:
                ans.append(num)

        return ans

