import random

def g(a,b):
    while b:
        a,b=b,a%b
    return a

def eg(a,b):
    if b==0:
        return a,1,0
    d,x,y=eg(b,a%b)
    return d,y,x-(a//b)*y

def inv(a,m):
    d,x,y=eg(a,m)
    if d!=1:
        return 0
    return x%m

def me(b,e,m):
    r=1
    b%=m
    while e:
        if e&1:
            r=r*b%m
        b=b*b%m
        e//=2
    return r
def isp(n):
    if n<2:
        return 0
    if n%2==0:
        return n==2
    i=3
    while i*i<=n:
        if n%i==0:
            return 0
        i+=2
    return 1

def gp():
    while 1:
        x=random.randrange(256, 1024)
        if isp(x):
            return x
        
def gen():
    p=gp()
    q=gp()
    while p==q:
        q=gp()
    n=p*q
    ph=(p-1)*(q-1)
    e=random.randrange(3,ph)
    while g(e,ph)!=1:
        e=random.randrange(3,ph)
    d=inv(e,ph)
    open("public_key.txt","w").write(str(e)+"\n"+str(n))
    open("private_key.txt","w").write(str(d)+"\n"+str(n))

    print("ok")

def rd(f):
    return list(map(int,open(f).read().split()))

def wr(f,a):
    o=open(f,"w")
    for x in a:
        o.write(str(x)+"\n")

def lk(f):
    a=open(f).read().split()
    return int(a[0]),int(a[1])

def enc():
    s=input("src:")
    k=input("key:")
    d=input("dst:")

    e,n=lk(k)
    a=rd(s)
    r=[]

    for x in a:
        r.append(me(x,e,n))

    wr(d,r)

def dec():
    s=input("src:")
    k=input("key:")
    d=input("dst:")

    e,n=lk(k)
    a=rd(s)
    r=[]

    for x in a:
        r.append(me(x,e,n))

    wr(d,r)

def main():
    while 1:
        print("1. Gerar um novo par de chaves pública/privada\n2. Criptografar um arquivo\n3. Descriptografar um arquivo\n4. Sair")
        c=input()

        if c=="1":
            gen()
        elif c=="2":
            enc()
        elif c=="3":
            dec()
        elif c=="4":
            break

main()