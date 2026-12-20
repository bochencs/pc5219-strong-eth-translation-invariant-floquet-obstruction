"""Small finite-field consistency and counterexample checks. Python 3, no imports outside stdlib."""
from itertools import product
from collections import Counter
from math import log2,cos,pi
from random import Random
rng=Random(5219)

def inner(x,y):
    return sum(a*b for a,b in zip(x,y))%5

def cyc(v):
    return [(v[i-1]+v[(i+1)%len(v)]-v[i])%5 for i in range(len(v))]

def step(x,y):
    return [(-b)%5 for b in y],[(a+b)%5 for a,b in zip(x,cyc(y))]

def phase(a,b):
    # U_ab = 5^(-N/2) ω^phase(a,b), U=D†H^{⊗N}
    return (inner(a,b)-3*inner(a,cyc(a)))%5

def add(x,y):
    return [(a+b)%5 for a,b in zip(x,y)]

def sub(x,y):
    return [(a-b)%5 for a,b in zip(x,y)]

def gate_test():
    n=3
    basis=list(product(range(5),repeat=n))
    for site in range(n):
        for j in [0,1]:
            x=[int(site==i and not j) for i in range(n)]
            y=[int(site==i and j) for i in range(n)]
            X,Y=step(x,y)
            # U W(x,y) = phase W(X,Y) U. Compare every matrix entry.
            differences={(phase(a,add(b,x))+inner(y,b)-phase(sub(a,X),b)-inner(Y,sub(a,X)))%5 for a in basis for b in basis}
            assert len(differences)==1
    print("N=3 exact gate conjugation for all six generators, 93750 entries")

def h_sparse(n,v):
    h=Counter()
    for i,(a,b) in v.items():
        for j,(c,d) in v.items():
            h[(j-i)%n]+=a*c+b*d
            for offset,sign in [(-1,1),(0,-1),(1,1)]:
                h[(j-i+offset)%n]+=sign*3*(a*d+b*c)
    return {i:c%5 for i,c in h.items() if c%5}

def table(n,rows):
    S=[0]*n
    T=[1]+[0]*(n-1)
    out=[]
    for j in range(5*rows):
        if not j%5: out.append(S)
        S,T=T,sub(cyc(T),S)
    return out

def profile(h,tab):
    return [sum(c*row[-i] for i,c in h.items())%5 for row in tab]

def symplectic_test(n,tab):
    for _ in range(5):
        v={i:(rng.randrange(5),rng.randrange(5)) for i in rng.sample(range(n),min(n,6))}
        h=h_sparse(n,v)
        b=profile(h,tab)
        x=[v.get(i,(0,0))[0] for i in range(n)]
        y=[v.get(i,(0,0))[1] for i in range(n)]
        X,Y=x,y
        for j in range(5*len(tab)):
            if not j%5: assert b[j//5]==(inner(x,Y)-inner(y,X))%5
            X,Y=step(X,Y)

def exhaustive(n):
    tab=table(n,n+2)
    symplectic_test(n,tab)
    vecs=list(product(range(5),repeat=2))
    # Global cyclic shift and nonzero scalar fix first site to one of these six.
    pairs=[{0:a} for a in [(0,1)]+[(1,v) for v in range(5)]]
    pairs+= [{0:v[0],j:b} for v in pairs for j in range(1,n) for b in vecs[1:]]
    zero_h=[]
    zero_b=[]
    weights=[]
    for v in pairs:
        h=h_sparse(n,v)
        if not h:zero_h.append(v)
        b=profile(h,tab)
        if not any(b):zero_b.append(v)
        weights.append(len(h))
    print("N",n,"one/two-site columns (normalized)",len(pairs),"h zero",len(zero_h),
          "b zero up to N+1",len(zero_b),"min h weight",min(weights))
    if n>=27:assert not zero_h and not zero_b
    if zero_h:print("h zero example",zero_h[0])
    if zero_b:print("b zero example",zero_b[0])

def patterns(n):
    steps=480
    tab=table(n,steps+1)
    for v in [{0:(1,0)},{0:(0,1),n//3:(0,4)},{0:(1,1),n//3:(1,1),2*n//3:(1,1)}]:
        b=profile(h_sparse(n,v),tab)
        vals={(b[i],b[j],b[j-i]) for i in range(1,steps) for j in range(i+1,steps+1)}
        # Find simple chain of constant symplectic products, first time zero.
        clique=[0]
        for j in range(1,steps+1):
            if all(b[j-i]==2 for i in clique):clique.append(j)
        print("N",n,"example",v,"triangle patterns",len(vals),"/125","ring times /5",clique)
    print("γ/2",-0.25*log2((1+cos(2*pi/5))/2))

if __name__=="__main__":
    gate_test()
    assert __debug__
    for n in [3,9,21,27,63,81]:exhaustive(n)
    patterns(63)
    patterns(81)
