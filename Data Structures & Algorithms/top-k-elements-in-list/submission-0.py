class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = dict()
        for n in nums:
            if n in d:
                d[n] += 1
            else:
                d[n] = 1
        srtd = list(map(lambda n: n[0], sorted(d.items(), key=lambda item: item[1], reverse=True)))

        return srtd[:k]