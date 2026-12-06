class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
         dic = {}
        #  dic [nums[i] : i]

         for i in range(len(nums)):
            if (target-nums[i]) in dic and dic[(target-nums[i])]!= i:
                # return [dic[nums[i]],dic[(target-nums[i])]]
                return[dic[(target-nums[i])],i]
                # print(i, nums[i])
                # print(dic)
            dic[nums[i]] = i
