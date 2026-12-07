import fractions
import math

a,b=map(int,input("Enter the numbers: ").split())
fractions.Fraction(a,b)
lcm=a*b//math.gcd(a,b)

print(lcm)