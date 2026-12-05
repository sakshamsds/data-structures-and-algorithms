class Solution:
    def decryptMessage(self, s: str) -> str:
        tokens = s.split(' ')
        res = []
        for token in tokens:
            encrypted, shifts = token.split('#')
            shifts = int(shifts)
            shifts %= 26
            decrypted = []
            for c in encrypted:
                diff = ord(c) - ord('a') - shifts
                # print(c, diff - ord('a'), ord('z') + diff - ord('a'))
                if diff >= 0:
                    decrypted.append(chr(diff + ord('a')))
                else:
                    decrypted.append(chr(ord('z') + diff + 1))
            res.append(''.join(decrypted))

        return ' '.join(res)