#!/usr/bin/env python3
"""big_int - Arbitrary precision integer arithmetic from scratch."""
import sys

class BigInt:
    def __init__(self, val=0):
        if isinstance(val, str):
            self.negative = val.startswith("-")
            self.digits = list(reversed([int(d) for d in val.lstrip("-") or "0"]))
        elif isinstance(val, int):
            self.negative = val < 0
            val = abs(val)
            self.digits = []
            if val == 0:
                self.digits = [0]
            while val > 0:
                self.digits.append(val % 10)
                val //= 10
        else:
            self.negative = val.negative
            self.digits = list(val.digits)
        self._strip()

    def _strip(self):
        while len(self.digits) > 1 and self.digits[-1] == 0:
            self.digits.pop()
        if self.digits == [0]:
            self.negative = False

    def __repr__(self):
        s = "".join(str(d) for d in reversed(self.digits))
        return ("-" if self.negative else "") + s

    def _abs_compare(self, other):
        if len(self.digits) != len(other.digits):
            return 1 if len(self.digits) > len(other.digits) else -1
        for i in range(len(self.digits)-1, -1, -1):
            if self.digits[i] != other.digits[i]:
                return 1 if self.digits[i] > other.digits[i] else -1
        return 0

    def _abs_add(self, other):
        result = BigInt(0)
        result.digits = []
        carry = 0
        for i in range(max(len(self.digits), len(other.digits))):
            a = self.digits[i] if i < len(self.digits) else 0
            b = other.digits[i] if i < len(other.digits) else 0
            s = a + b + carry
            result.digits.append(s % 10)
            carry = s // 10
        if carry:
            result.digits.append(carry)
        return result

    def _abs_sub(self, other):
        result = BigInt(0)
        result.digits = []
        borrow = 0
        for i in range(len(self.digits)):
            a = self.digits[i]
            b = other.digits[i] if i < len(other.digits) else 0
            diff = a - b - borrow
            if diff < 0:
                diff += 10
                borrow = 1
            else:
                borrow = 0
            result.digits.append(diff)
        result._strip()
        return result

    def __add__(self, other):
        other = BigInt(other) if isinstance(other, int) else other
        if self.negative == other.negative:
            r = self._abs_add(other)
            r.negative = self.negative
            r._strip()
            return r
        cmp = self._abs_compare(other)
        if cmp >= 0:
            r = self._abs_sub(other)
            r.negative = self.negative
        else:
            r = other._abs_sub(self)
            r.negative = other.negative
        r._strip()
        return r

    def __sub__(self, other):
        other = BigInt(other) if isinstance(other, int) else other
        neg_other = BigInt(other)
        neg_other.negative = not other.negative
        return self.__add__(neg_other)

    def __mul__(self, other):
        other = BigInt(other) if isinstance(other, int) else other
        result = BigInt(0)
        for i, d in enumerate(other.digits):
            temp = BigInt(0)
            temp.digits = [0]*i
            carry = 0
            for sd in self.digits:
                prod = sd * d + carry
                temp.digits.append(prod % 10)
                carry = prod // 10
            if carry:
                temp.digits.append(carry)
            temp._strip()
            result = result._abs_add(temp)
        result.negative = self.negative != other.negative
        result._strip()
        return result

    def __eq__(self, other):
        other = BigInt(other) if isinstance(other, int) else other
        return self.negative == other.negative and self.digits == other.digits

def test():
    a = BigInt("12345678901234567890")
    b = BigInt("98765432109876543210")
    c = a + b
    assert str(c) == "111111111011111111100"
    d = b - a
    assert str(d) == "86419753208641975320"
    e = BigInt(999) * BigInt(999)
    assert str(e) == "998001"
    assert BigInt(0) + BigInt(0) == BigInt(0)
    f = BigInt(-5) + BigInt(3)
    assert str(f) == "-2"
    g = BigInt(3) - BigInt(5)
    assert str(g) == "-2"
    h = BigInt(-3) * BigInt(-4)
    assert str(h) == "12"
    assert str(BigInt("0")) == "0"
    print("All tests passed!")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("big_int: Arbitrary precision integers. Use --test")
