from Crypto.Util.number import getPrime, inverse, getRandomRange
from prettytable import PrettyTable

def nonSingularECPrime(p: int) -> list:
    allNonSingularEC = []
    for a in range(0, p):
        for b in range(0, p):
            condition = ((4*pow(a, 3)) + (27*pow(b, 2))) % p
            if condition != 0:
                allNonSingularEC.append((a, b))
    return allNonSingularEC

def nonSingularECNbitsPrime(p: int) -> tuple:
    while 1:
        a = getRandomRange(0, p)
        b = getRandomRange(0, p)
        condition = ((4*pow(a, 3)) + (27*pow(b, 2))) % p
        if condition != 0:
            return (a, b)

def pointsInEC(a: int, b: int, p: int) -> list:
    QR = {}
    for n in range(0, p):
        pot = pow(n, 2, p) % p
        if pot not in QR:
            QR[pot] = []
        QR[pot].append(n)
        
    points = []
    points.append((0,1,0))
    for i in range(0, p):
        result = (pow(i, 3) + (a*i) + b) % p
        if result in QR:
            for root in QR[result]:
                points.append((i, root, 1))
                
    return points

def additionPoints(p: tuple, q: tuple, a: int, b: int, prime: int) -> tuple:
    if p == (0,1,0):
        return q
    elif q == (0,1,0):
        return p
    
    op = q[0]-p[0]
    if op != 0:
        inv = inverse(op, prime)    
        lam = (((q[1]-p[1])%prime) * inv)%prime
        x3 = (pow(lam, 2, prime) - q[0] - p[0]) % prime
        y3 = (lam*(p[0]-x3)-p[1]) % prime
        return (x3, y3, 1)
    else:
        return (0, 1, 0)

def doublingPoint(p: tuple, a: int, b: int, prime: int) -> tuple:
    if p==(0,1,0):
        return p
    
    op = 2*p[1]
    if op != 0:
        inv = inverse(op, prime)
        lam = ((3*pow(p[0], 2) + a) * inv) % prime
        x3 = (pow(lam, 2, prime) - p[0] - p[0]) % prime
        y3 = (lam*(p[0]-x3)-p[1]) % prime
        return (x3, y3, 1)
    else:
        return (0, 1, 0)

if __name__ == "__main__":
    while(1):
        print("\n\t\t----- Elliptic Curves -----")
        print("1) Find a,b\n2) Find a,b with N-bit prime number\n3) Rational points\n4) P + Q\n5) 2P\n6) Exit")
        option = int(input("\nSelect an option: "))
        
        match(option):
            case 1: 
                prime = int(input("\nWrite a prime number: "))
                allEC = nonSingularECPrime(prime)
                
                table = PrettyTable()
                table.field_names = ["a", "b", "Elliptic Curve"]
                for EC in allEC:
                    table.add_row([EC[0], EC[1], f"y^2 = x^3 + {EC[0]}x + {EC[1]}"])
                print(table)
                print(f"There are {len(allEC)} non-singular EC")
            case 2:
                size = int(input("\nWrite a size in bits of the prime number: "))
                prime = getPrime(size)
                EC = nonSingularECNbitsPrime(prime)
                print(f"Prime number: {prime}\nA valid elliptic curve is: y^2 = x^3 + {EC[0]}x + {EC[1]}")
            case 3:
                a, b, prime = map(int, input("Write a elliptic curve -> a b prime: ").split())
                allPoints = pointsInEC(a, b, prime)
                print(f"E: {allPoints}")
                print(f"|E|: {len(allPoints)}")
            case 4:
                a, b, prime = map(int, input("Write a elliptic curve -> a b prime: ").split())
                p = tuple(map(int, input("Write a point P -> x1 y1 z1: ").split()))
                q = tuple(map(int, input("Write a point Q -> x2 y2 z2: ").split()))
                if p == q:
                    print(f"P != Q. Select option 5 for doubling point")
                else:
                    r = additionPoints(p, q, a, b, prime)
                    print(f"P + Q = {p} + {q} = {r}")
            case 5:
                a, b, prime = map(int, input("Write a elliptic curve -> a b prime: ").split())
                p = tuple(map(int, input("Write a point P -> x y z: ").split()))
                r = doublingPoint(p, a, b, prime)
                print(f"P + P = 2P = {p} + {p} = {r}")
            case 6: 
                exit(0)