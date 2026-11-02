from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}                                         # Line 1
        freq = [[] for i in range(len(nums) + 1)]          # Line 2
        
        for n in nums:                                     # Line 3
            count[n] = 1 + count.get(n, 0)                 # Line 4
            
        for n, c in count.items():                         # Line 5
            freq[c].append(n)                              # Line 6
            
        res = []                                           # Line 7
        for i in range(len(freq) - 1, 0, -1):              # Line 8
            for n in freq[i]:                              # Line 9
                res.append(n)                              # Line 10
                if len(res) == k:                          # Line 11
                    return res                             # Line 12