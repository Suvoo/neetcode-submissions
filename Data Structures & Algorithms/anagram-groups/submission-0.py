class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        def_dic = defaultdict(list)

        for i in range(len(strs)):
            srted = ''.join(sorted(strs[i]))
            def_dic[srted].append(strs[i])
        return list(def_dic.values())       