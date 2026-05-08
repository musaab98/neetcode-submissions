class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = {}      # empty dictionary
        for i in nums:
            try:
                if s[i] == True:
                    return True
            except:
                s[i] = True
        return False