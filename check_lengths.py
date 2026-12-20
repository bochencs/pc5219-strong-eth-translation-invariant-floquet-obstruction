"""Exact tests for arithmetic lengths, folded sectors and repeated obstructions."""
from itertools import product
from math import gcd
from random import Random

def size(n):
    i=3
    best=0
    while i<n:
        j=i
        while j<n:
            best=max(j,best)
            j*=7
        i*=3
    assert 3*best>n and 3<=best<n
    return best

def arithmetic():
    count=0
    for i in range(1,15):
        for j in range(10):
            n=3**i*7**j
            g=gcd(n,63)
            h=n//g
            assert pow(5,6*h,n)==1
            for p in (3,7):
                if h%p==0:
                    assert pow(5,6*(h//p),n)!=1
            e=3**(i-1)
            if j:
                f=3*7**(j-1)
                e=e*f//gcd(e,f)
            assert pow(5,e,n)==n-1
            count+=1
    print("arithmetic checks of extension degree and simultaneous inversion",count)

def folded(n,m,s):
    order=[(j+s)%n for j in list(range(0,m,2))+list(range(m-2,0,-2))]
    A=set(order)
    assert len(A)==m
    expected=sorted(tuple(sorted((x,y))) for x,y in zip(order,order[1:]+order[:1]))
    actual=[]
    for r in range(4):
        seen=set()
        for start in range(r,n,4):
            path=[(start+t)%n for t in range(3)]
            assert all(x not in seen for x in path)
            seen.update(path)
            bits=tuple(int(x in A) for x in path)
            bond={(1,1,1):(0,2),(0,1,1):(1,2),(1,1,0):(0,1)}.get(bits)
            if bond:
                actual.append(tuple(sorted(path[j] for j in bond)))
    assert sorted(actual)==expected
    assert [j for j in A if (j+1)%n not in A]==[(s+m-1)%n]
    return A

def intervals():
    total=0
    for n in list(range(4,100,4))+[148,244,344,444,732,1024,2188,2404]:
        m=size(n)
        trials=list(range(n)) if n<100 else sorted({0,1,2,3,n-1,n-m,n-m+1})
        sets=[folded(n,m,s) for s in trials]
        total+=len(sets)
        for i,A in enumerate(sets):
            end=(trials[i]+m-1)%n
            for j,B in enumerate(sets):
                if i!=j:
                    assert (A^B)&{end,(end+1)%n}
        if n<=16:
            count=0
            for bits in product((0,1),repeat=n):
                if sum(bits)==m and sum(u*(1-v) for u,v in zip(bits,bits[1:]+bits[:1]))==1:
                    assert {j for j,b in enumerate(bits) if b} in sets
                    count+=1
            assert count==n
    print("folded exact edge lists and boundary checks",total,"translated intervals")
def repeated():
    # The same nearest-neighbor inverse controlled phase and single-site
    # Fourier have exact ring action U_ab=q^(-N/2) omega^(a.b-sum a_i a_i+1).
    # For any repeated exponent, the phase from a single X^x Z^z column
    # cancels. Arithmetic stays integral even for q even.
    for q in (2,3,4,5,6,8,9):
        r=2*q
        L=7
        n=r*L
        rng=Random(4*q)
        def dot(x,y):
            return sum(a*b for a,b in zip(x,y))%q
        def cyc(x):
            return [(x[j-1]+x[(j+1)%n])%q for j in range(n)]
        def add(x,y):
            return [(a+b)%q for a,b in zip(x,y)]
        def neg(x):
            return [-a%q for a in x]
        def phi(a,b):
            return (dot(a,b)-dot(a,a[1:]+a[:1]))%q
        for _ in range(50):
            x,z=([rng.randrange(q) for _ in range(L)]*r for k in range(2))
            a,b=([rng.randrange(q) for _ in range(n)] for k in range(2))
            X,Z=neg(z),add(x,cyc(z))
            assert X[:L]*r==X and Z[:L]*r==Z
            assert (phi(a,add(b,x))+dot(z,b)-phi(add(a,neg(X)),b)-dot(Z,add(a,neg(X))))%q==0
            assert dot(z,X)==0
        # Generalized Pauli phase powers expressed in 2q-th roots.
        for x,z in product(range(q),repeat=2):
            assert (x*z*(2*q)*(2*q-1)//2)%q==0
        print("q",q,"repetitions",r,"exact conjugation samples",50)

if __name__=='__main__':
    assert __debug__
    arithmetic()
    intervals()
    repeated()
