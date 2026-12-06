class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        k_count={}
        for i in range(len(nums)):
            k_count[nums[i]]=k_count.get(nums[i],0)+1
        result = sorted(k_count, key=k_count.get,reverse=True)

        return result[:k]
