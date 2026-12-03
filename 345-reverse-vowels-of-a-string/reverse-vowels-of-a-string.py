class Solution:
    def reverseVowels(self, s: str) -> str:
        result = list(filter(lambda item: item[1].lower() in "aeiou", enumerate(s)))
        chars = list(s)
        reversed_vowels = [item[1] for item in reversed(result)]
        for (idx, _), rev_vowel in zip(result, reversed_vowels):
            chars[idx] = rev_vowel
        return "".join(chars)