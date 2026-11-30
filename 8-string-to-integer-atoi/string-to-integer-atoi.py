
class Solution:
    def myAtoi(self, s):
        i = 0
        n = len(s)

        # Step 1: Skip leading spaces
        while i < n and s[i] == ' ':
            i += 1

        # Step 2: Check the sign
        sign = 1

        if i < n and s[i] == '-':
            sign = -1
            i += 1
        elif i < n and s[i] == '+':
            i += 1

        # Step 3: Convert digits
        result = 0

        while i < n and '0' <= s[i] <= '9':
            digit = ord(s[i]) - ord('0')
            result = result * 10 + digit
            i += 1

        # Step 4: Apply the sign
        result *= sign

        # Step 5: Handle 32-bit overflow
        if result < -(2**31):
            return -(2**31)

        if result > 2**31 - 1:
            return 2**31 - 1

        return result
