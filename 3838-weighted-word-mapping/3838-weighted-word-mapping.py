class Solution:
    def mapWordWeights(self, words: list[str], weights: list[int]) -> str:
        result = []

        for word in words:
            # 1. Sum the weight of each character using 0-based ASCII offset
            total_weight = sum(weights[ord(ch) - ord("a")] for ch in word)

            # 2. Reduce modulo 26 into [0, 25]
            rem = total_weight % 26

            # 3. Map in reverse alphabetical order: 0 -> 'z', ..., 25 -> 'a'
            result.append(chr(ord("z") - rem))

        return "".join(result)