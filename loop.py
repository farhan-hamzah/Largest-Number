from typing import List
from functools import cmp_to_key

class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        # convert semua angka ke string
        nums = list(map(str, nums))
        
        # comparator untuk custom sort
        def compare(x, y):
            if x + y > y + x:
                return -1   # x lebih dulu
            elif x + y < y + x:
                return 1    # y lebih dulu
            else:
                return 0
        
        # sort dengan comparator
        nums.sort(key=cmp_to_key(compare))
        
        # join hasil
        result = ''.join(nums)
        
        # handle kasus leading zero (misal [0,0])
        return '0' if result[0] == '0' else result
