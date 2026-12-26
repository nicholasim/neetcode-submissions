class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        first_string, second_string = {}, {}


        for letter in s:
            if letter in first_string:
                first_string[letter] += 1
            else:
                first_string[letter] = 1
        
        for letter in t:
            if letter in second_string:
                second_string[letter] += 1
            else:
                second_string[letter] = 1

        return first_string == second_string
        