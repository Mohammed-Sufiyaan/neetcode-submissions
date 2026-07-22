class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for s in strs:
            # Step 1: count how many times each letter appears
            count = {}
            for c in s:
                if c not in count:
                    count[c] = 0
                count[c] += 1

            # Step 2: turn the counts into a key we can compare
            # sorted(count.items()) makes it consistent regardless of insertion order
            key = tuple(sorted(count.items()))

            # Step 3: bucket the string under that key
            if key not in groups:
                groups[key] = []
            groups[key].append(s)

        return list(groups.values())