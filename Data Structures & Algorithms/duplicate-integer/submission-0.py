class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums:
            if len(seen)!=0 and num in seen: 
                return True
            seen.add(num)
        return False