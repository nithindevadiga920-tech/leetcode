class Solution:
    def reverseVowels(self, s: str) -> str:
        if len(s) < 2:
            return s

        vowel_chars = set("aeiouAEIOU")

        chars = list(s)
        left, right = 0, len(chars) - 1

        while left < right:
            if chars[left] not in vowel_chars:
                left += 1
            elif chars[right] not in vowel_chars:
                right -= 1
            else:
                chars[left], chars[right] = chars[right], chars[left]
                left += 1
                right -= 1
        return "".join(chars)