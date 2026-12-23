class Solution:
    def countVowels(self, word: str) -> int:
        total = 0
        n = len(word)

        for i, c in enumerate(word):
            if c in 'aeiou':
                total += (i + 1) * (n - i)    # pick left and right ptr and make a substring

        return total
