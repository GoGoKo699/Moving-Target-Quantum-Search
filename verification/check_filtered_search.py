"""Check filter normalization and the improvement over all fixed lengths."""
from math import asin, sin, cos, sqrt, tan, pi

lo, hi = 0.001, pi/4
for _ in range(52):
    u = (lo + hi)/2
    if tan(2*u) < 4*u:
        lo = u
    else:
        hi = u
fixed = sin(2*u)**2/u
a = 5/8
print("fixed", fixed, "root", u)
for m in (100, 1000, 10000, 10**6):
    theta = asin(1/m)
    t, r = m//2, m//10
    x, y = cos(2*t*theta), sin(2*t*theta)
    assert abs((1-a*a)*x*x + (a*x)**2 + y*y - 1) < 1e-12
    prob = (a*x*sin((2*r+1)*theta)+y*cos((2*r+1)*theta))**2
    rate = m*prob/(t+a*a*(r+1))
    print(m*m, prob, rate)
assert rate > fixed and abs(rate - 1.4753063203) < 1e-5
