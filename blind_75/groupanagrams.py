class Solution():
    def groupAnagrams(self, strs):
        dictwords = {}
        for word in strs:
            key = "".join(sorted(word))
            if key not in dictwords:
                dictwords[key] = []
            dictwords[key].append(word)
        return dictwords.values()
            
a = Solution()
a.groupAnagrams(["beb","ebb","bbe"])