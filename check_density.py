"""Finite exact checks for cyclic obstructions and the exceptional even rings."""
from itertools import product
from math import gcd
from check import h_sparse,step,inner

def order(p,d):
    y=p%d
    h=1
    while y!=1:
        h+=1
        y=y*p%d
    return h

def find_nonzero_ideal(p,d):
    # Brute force only on small fields and lengths. For odd characteristic,
    # translation and scalar normalization let us fix the first entry.
    for middle in product(range(p),repeat=d-2):
        x=[1,*middle,(-sum(middle)-1)%p]
        if all(sum(a*b for a,b in zip(x,x[k:]+x[:k]))%p==0 for k in range(d)):
            return x
    return None

def factors(n):
    d=2
    out=set()
    while d*d<=n:
        if n%d==0:
            out.add(d)
            while n%d==0:
                n//=d
        d+=1
    if n>1:
        out.add(n)
    return out

def extensions():
    count=0
    tests=0
    for n in range(3,12000,6):
        if n%5==0:
            continue
        primes=factors(n)
        K=1
        for p in primes:
            o=order(5,p)
            K=K*o//gcd(K,o)
        g=gcd(n,pow(5,K,n)-1)
        L=n//g
        assert pow(5,K*L,n)==1
        for p in factors(L):
            assert pow(5,K*(L//p),n)!=1
        if all(order(5,p)%4==2 for p in primes):
            assert pow(5,K*L//2,n)==n-1
        for D in [3,9,27]:
            if n%D==0 and all(p%D!=1 for p in primes):
                E=1
                while n%(3*D*E)==0:
                    E*=3
                assert L%E==0
                tests+=1
        count+=1
    print("arithmetic projection tests",count,"divisibility lower bounds",tests)

def cyclic():
    for p,d in [(2,3),(2,5),(2,7),(2,9),(2,15),(3,5),(3,7),(3,8),(5,3),(5,4),(5,6),(5,8),(7,3)]:
        assert gcd(p,d)==1
        c=find_nonzero_ideal(p,d)
        no_inverse=not any(pow(p,e,d)==d-1 for e in range(order(p,d)))
        assert bool(c)==no_inverse
        print("p",p,"d",d,"isotropic orbit",c)

def even():
    checked=0
    for n in range(6,601,12):
        a=(n//2+1)//2
        v={}
        for shift,sign in [(0,1),(n//2,-1)]:
            for pos,x,y in [(shift,-sign,sign),(shift+a,-sign,0),(shift-a,sign,0)]:
                x0,y0=v.get(pos%n,(0,0))
                v[pos%n]=((x+x0)%5,(y+y0)%5)
        assert any(v.values()) and len(v)<=6 and not h_sparse(n,v)
        if n<=100:
            x=[v.get(i,(0,0))[0] for i in range(n)]
            y=[v.get(i,(0,0))[1] for i in range(n)]
            X,Y=x,y
            for i in range(2*n+1):
                assert (inner(x,Y)-inner(y,X))%5==0
                X,Y=step(X,Y)
        checked+=1
    print("six-site obstruction on 3 times twice odd lengths",checked)

if __name__=='__main__':
    assert __debug__
    extensions()
    cyclic()
    even()
