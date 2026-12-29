class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # initializing a hash set to store seen values
        seen=set()
        #iterating through each number in array nums
        for n in nums:
            if n in seen:
                return True #duplicate found
            seen.add(n) #adding unseen value to group with seen
        return False
            


