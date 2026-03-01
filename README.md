# Elliptic Curves

The curve has the form:

    y² = x³ + ax + b

Points are represented as:

- Affine point: (x, y, z) with z = 1  
- Point at infinity: (0, 1, 0)

---

### 1. Find All Non-Singular Curves (a, b)

For a given finite field Zp*, the program finds all values of `a` and `b` such that the curve is **non-singular**.

A curve is non-singular if:

    4a³ + 27b² ≠ 0 (mod p)

### 2. Generate One Non-Singular Curve with Prime of N Bits

Generates:

- A prime number `p` with N bits
- A valid pair `(a, b)` such that the curve is non-singular over Zp*

Condition checked:

    4a³ + 27b² ≠ 0 (mod p)

### 3. Find Rational Points of a Curve

Given a curve and a prime field Zp*, the program finds all points (x, y) that satisfy:

    y² ≡ x³ + ax + b (mod p)

### 4. Point Addition (P + Q)

Implements elliptic curve point addition.

If:

    P = (x1, y1, 1)
    Q = (x2, y2, 1)

The program computes:

    R = P + Q

### 5. Point Doubling (2P)

Implements point doubling.

If:

    P = (x, y, 1)

The program computes:

    2P