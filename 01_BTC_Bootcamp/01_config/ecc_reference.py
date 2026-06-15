"""Reference implementation of finite-field and elliptic-curve arithmetic.

Instructor handout for the Day 1 morning lab. If your team is behind
schedule, you may use this instead of finishing your own classes:

    from ecc_reference import finite_pow, FieldElement, Point

then re-run the notebook cells from the Section 3 test cell onward and
continue with Section 5 (discrete logarithms) and Section 7 (Schnorr).

Educational code: standard library only, not production-ready.
"""


def finite_pow(base: int, exponent: int, prime: int) -> int:
    """Return base**exponent in F_prime, including negative exponents."""
    base = base % prime
    if base == 0:
        if exponent < 0:
            raise ZeroDivisionError("0 has no multiplicative inverse")
        return 0 if exponent else 1
    # Fermat: a**(p-1) == 1 for nonzero a, so reduce the exponent mod p - 1.
    exponent = exponent % (prime - 1)
    return pow(base, exponent, prime)


class FieldElement:
    """The number num in the finite field F_prime."""

    def __init__(self, num: int, prime: int):
        if num < 0 or num >= prime:
            raise ValueError(f"num={num} is not in the range 0 to {prime - 1}")
        self.num = num
        self.prime = prime

    def __repr__(self):
        return f"FieldElement_{self.prime}({self.num})"

    def __eq__(self, other):
        if other is None:
            return False
        return self.num == other.num and self.prime == other.prime

    def __ne__(self, other):
        return not (self == other)

    def __add__(self, other):
        assert self.prime == other.prime
        return FieldElement((self.num + other.num) % self.prime, self.prime)

    def __sub__(self, other):
        assert self.prime == other.prime
        return FieldElement((self.num - other.num) % self.prime, self.prime)

    def __mul__(self, other):
        assert self.prime == other.prime
        return FieldElement((self.num * other.num) % self.prime, self.prime)

    def __pow__(self, exponent):
        return FieldElement(finite_pow(self.num, exponent, self.prime), self.prime)

    def __truediv__(self, other):
        assert self.prime == other.prime
        return self * other**-1

    def __rmul__(self, coefficient: int):
        return FieldElement((coefficient * self.num) % self.prime, self.prime)


class Point:
    """A point on the curve y^2 = x^3 + ax + b over a finite field.

    The point at infinity (the group identity) is Point(None, None, a, b).
    """

    def __init__(self, x, y, a, b):
        self.a = a
        self.b = b
        self.x = x
        self.y = y

        if self.x is None and self.y is None:
            return

        if self.y**2 != self.x**3 + self.a * self.x + self.b:
            raise ValueError(f"({self.x}, {self.y}) is not on the curve")

    def __repr__(self):
        if self.x is None:
            return "Point(infinity)"
        return f"Point({self.x}, {self.y})"

    def __eq__(self, other):
        return (
            self.x == other.x
            and self.y == other.y
            and self.a == other.a
            and self.b == other.b
        )

    def __ne__(self, other):
        return not (self == other)

    def __add__(self, other):
        if self.a != other.a or self.b != other.b:
            raise TypeError("Points are not on the same curve")

        # 1. self is the identity.
        if self.x is None:
            return other
        # 2. other is the identity.
        if other.x is None:
            return self
        # 3. Same x, inverse y: vertical line, so the sum is infinity.
        if self.x == other.x and self.y != other.y:
            return Point(None, None, self.a, self.b)
        # 4. Distinct points: chord slope.
        if self.x != other.x:
            s = (other.y - self.y) / (other.x - self.x)
            x3 = s**2 - self.x - other.x
            y3 = s * (self.x - x3) - self.y
            return Point(x3, y3, self.a, self.b)
        # 5. Doubling a point whose tangent is vertical (y == 0).
        if self.y == 0 * self.x:
            return Point(None, None, self.a, self.b)
        # 6. Doubling: tangent slope.
        s = (3 * self.x**2 + self.a) / (2 * self.y)
        x3 = s**2 - 2 * self.x
        y3 = s * (self.x - x3) - self.y
        return Point(x3, y3, self.a, self.b)

    def __rmul__(self, coefficient: int):
        # Double-and-add: walk the bits of the coefficient.
        coef = coefficient
        current = self
        result = Point(None, None, self.a, self.b)
        while coef:
            if coef & 1:
                result = result + current
            current = current + current
            coef >>= 1
        return result
