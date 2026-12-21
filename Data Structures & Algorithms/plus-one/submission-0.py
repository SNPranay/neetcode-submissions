class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)
        
        s = digits[-1] + 1
        digits[-1] = s%10
        carry = s//10

        for i in range(n-2, -1, -1):
            s = digits[i] + carry
            digits[i] = s%10
            carry = s//10

        if carry:
            digits.insert(0, 1)
        
        return digits