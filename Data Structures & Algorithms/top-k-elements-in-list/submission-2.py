class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        dic = Counter(nums)
        dic = sorted(dic.items(),key=lambda x:x[1],reverse = True) #sort by values
        # print(dic)
        i,ans =0,[]

        while k>0:
            ans.append(dic[i][0])
            i+=1
            k-=1
        # print(ans)

        return ans