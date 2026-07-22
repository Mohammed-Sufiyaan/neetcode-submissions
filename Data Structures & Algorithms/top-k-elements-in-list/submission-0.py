class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)                     # value -> frequency
        buckets = [[] for _ in range(len(nums) + 1)]  # index = frequency

        for num, freq in count.items():
            buckets[freq].append(num)             # place num in its frequency bucket

        result = []
        for freq in range(len(buckets) - 1, 0, -1):  # high freq -> low
            for num in buckets[freq]:
                result.append(num)
                if len(result) == k:
                    return result