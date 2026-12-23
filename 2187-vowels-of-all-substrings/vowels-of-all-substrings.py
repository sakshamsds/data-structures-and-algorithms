class Solution:
    def countVowels(self, word: str) -> int:
        contribution = 0
        total = 0

        for i, c in enumerate(word):
            if c in 'aeiou':
                total += i + 1      # contribution to previous substrings
            contribution += total   # contribution to main

        return contribution
