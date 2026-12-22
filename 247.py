
class Solution:
    def reverse(self, x: int) -> int:
        x_str = str(x)
        new_x = x_str[::-1]

        if len(new_x) > 10:
            return 0

        if len(new_x) == 10 and new_x > "2147483647":
            return 0

        return int(new_x)
        

obj = Solution()
print((obj.reverse(123)))