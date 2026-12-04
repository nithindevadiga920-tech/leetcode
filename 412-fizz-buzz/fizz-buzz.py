class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        nums = list(range(1, n+1))

        result = list(map(
            lambda x: "FizzBuzz" if x % 15 == 0 else ("Fizz" if x % 3 == 0 else ("Buzz" if x % 5 == 0 else str(x))), 
            nums
        ))
        return result