class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        ans =set()

        l,r,n = 0,1,len(s)
        res = 1
        if len(s) == 0: return 0
        ans.add(s[l])

        while r < n:
            while s[r] in ans:
                ans.remove(s[l])
                l+=1

            ans.add(s[r])
            r+=1
            res = max(res, r - l)
            # print(ans,res)
        return res