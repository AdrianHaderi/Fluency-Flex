import random
import math
from fractions import Fraction

def NumberTimesDecimal():
    a = random.randint(100,1000)
    b = random.randint(11,19)
    b/=10
    answer = round(a*b,5)
    return f"{a} x {b}"

def NumberDivideNumber():
    a = random.randint(1000,10000)
    b = random.randint(2,9)
    answer = a/b
    return f"{a} ÷ {b}"

def LowestCommonMultiple():
    a = random.randint(1,10)
    b = random.randint(2,6)
    c = random.randint(2,6)
    while c == b:
        c = random.randint(2,6)
    gcd = math.gcd(a*b,a*c)
    answer = int(((a*b)*(a*c)) / gcd)
    return f"{a*b} and {a*c}"

def HighestCommonFactor():
    a = random.randint(1,10)
    b = random.randint(2,6)
    c = random.randint(2,6)
    while c == b:
        c = random.randint(2,6)
    answer = math.gcd(a*b,a*c)
    print(f" the HCF is {answer}")
    return f"{a*b} and {a*c}"

def ProductOfPrimeFactors():
    a = random.randint(2,6)
    b = random.randint(2,6)
    c = random.randint(2,6)
    
    return f"{a*b*c}"

def BIDMAS():
    pass

def AddingTwoFractions():
    a = random.randint(1,9)
    b = random.randint(1,9)
    c = random.randint(1,9)
    d = random.randint(1,9)
    return f"{a}/{b} + {c}/{d}"
    a = a*d
    c = c*a
    den = b*d
    print(Fraction(a+c,den))

def TimesTwoFractions():
    a = random.randint(1,9)
    b = random.randint(1,9)
    c = random.randint(1,9)
    d = random.randint(1,9)
    return f"{a}/{b} x {c}/{d}"

def ConvertIntoImproperFraction():
    a = random.randint(1,9)
    b = random.randint(1,9)
    c = random.randint(1,9)
    return f"{a} {b}/{c}"

def Rounding():
    a = random.randint(1000,10000)
    b = random.randint(1,3)
    return f"{a} to {b}sf"
    
def SmallestToBiggest():
    a = random.randint(1,9)
    b = 0
    c = random.randint(1,9)
    d = random.randint(1,9)
    while d == c:
        d = random.randint(1,9)
    array = [b,c,d]
    return f"{a}.{random.choice(array)}{random.choice(array)}{random.choice(array)}   {a}.{random.choice(array)}{random.choice(array)}{random.choice(array)}   {a}.{random.choice(array)}{random.choice(array)}{random.choice(array)}   {a}.{random.choice(array)}{random.choice(array)}{random.choice(array)}"

def Simplify():
    a = random.randint(-9,9)
    while a == 0:
        a = random.randint(-9,9)
    b = random.randint(1,9)
    c = random.randint(1,9)
    d = random.randint(1,9)
    array = ["+","-"]
    return f"{a}x{random.choice(array)}{b}y{random.choice(array)}{c}x{random.choice(array)}{d}y"

def ExpandingBrackets():
    a = random.randint(1,9)
    b = random.randint(1,9)
    c = random.randint(1,9)
    array = ["+","-"]
    print(f"Expand {a}({b}a{random.choice(array)}{c})")

def FactoriseTwoTerms():
    a = random.randint(2,9)
    b = random.randint(1,5)
    c = random.randint(1,5)
    while c == b:
        c = random.randint(1,5)
    array = ["+","-"]
    print(f"Factorise {a*b}x{random.choice(array)}{a*c}")

def SolvingEquations():
    pass

def FindingAreaOfSquare():
    a = random.randint(5,20)
    b = random.randint(5,20)
    while a == b:
        a = random.randint(5,20)

def FindingAreaOfATriangle():
    a = random.randint(5,20)
    b = random.randint(5,20)
    while a == b:
        a = random.randint(5,20)

def FindingPerimeter():
    a = random.randint(11,99)
    a/=10

def AnglesOnAStraightLine():
    a = random.randint(90,170)

def CorrespondingAngles():
    a = random.randint(45,135)

def BoxMethod():
    a = random.randint(2,4)
    b = random.randint(7,14)
    c = random.randint(7,14)
    while c == b:
        c = random.randint(7,14)
    d = a*b
    e = a*c
    f = b 

def Ratio():
    a = random.randint(5,10)
    b = random.randint(5,10)
    while b == a:
        b = random.randint(5,10)
    
def NumberTimesPowerOfTen():
    a = random.randint(1000,10000)
    b = random.randint(2,5)
    b **= 10

def NumberDivideDecimal():
    a = random.randint(1,9)
    b = random.randint(1,9)
    c = a*b
    b /= 100

def Estimate():
    a = random.randint(100,1000)
    b = random.randint(20,100)

def AddingTwoNumbers():
    a = random.randint(-20,20)
    while a == 0:
        a = random.randint(-20,20)
    b = random.randint(5,20)
    array = ["+","-"]
    print(f"Calculate {a}{random.choice(array)}{b}")

def ErrorInterval():
    a = random.randint(1,20)
    b = random.randint(1,2)
    errorinterval = 0
    if b == 1:
        errorinterval = 0.5
    else:
        errorinterval = 0.05

def DividingTwoFractions():
    a = random.randint(1,9)
    b = random.randint(2,9)
    c = random.randint(2,9)
    while c == b:
        c = random.randint(2,9)
    d = random.randint(2,9)
    while d == b or c:
        d = random.randint(2,9)
    e = random.randint(2,9)
    while e == d or b or c:
        e = random.randint(2,9)
    b = a*b
    c = a*c
    d = a*d
    e = a*e

def ExpandAndSimplify():
    a = random.randint(1,9)
    b = random.randint(1,9)

def FactoriseQuadratic():
    a = random.randint(-9,9)
    while a == 0:
        a = random.randint(-9,9)
    b = random.randint(-9,9)
    while b == 0:
        b = random.randint(-9,9)

def SimplifyPowers():
    pass

def Substitution():
    a = random.randint(-5,5)
    while a == 0:
        a = random.randint(-5,5)
    b = random.randint(-5,5)
    while b == 0:
        b = random.randint(-5,5)
    c = random.randint(2,9)
    d = random.randint(2,9)
    array = ["+","-"]

def PercentagesOfNumbers():
    a = random.randint(1,99)
    b = random.randint(1,99)

def MakeXTheSubject():
    pass

def FindingTheMidpoint():
    a = random.randint(1,20)
    b = random.randint(1,20)
    c = random.randint(1,20)
    d = random.randint(1,20)

def TableOfValues():
    a = random.randint(-9,9)
    while a == 0:
        a = random.randint(-9,9)
    b = random.randint(-9,9)
    while b == 0:
        b = random.randint(-9,9)
    
def GradientAndYIntercept():
    a = random.randint(-9,9)
    while a == 0:
        a = random.randint(-9,9)
    b = random.randint(-9,9)
    while b == 0:
        b = random.randint(-9,9)
    array = ["+","-"]

def FindACoordinate():
    a = random.randint(-9,9)
    while a == 0:
        a = random.randint(-9,9)
    b = random.randint(-9,9)
    while b == 0:
        b = random.randint(-9,9)
    c = random.randint(-9,9)
    array = ["+","-"]


