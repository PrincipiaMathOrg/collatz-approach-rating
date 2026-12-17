"""Integer replay of the two fixed centers for the one-level implication.
Read only. No bound on the parameter is tested or inferred in the centre check.
Run python dyadic.py from this folder.
"""
def centre(x,j):
    count=0
    for _ in range(j):
        if x%2:
            count+=1
            x=(3*x+1)//2
        else:x=x//2
    return x,count
def forms(j):
    # One more shortcut at the odd-cofactor ray gives two odd slopes.
    A,o=centre(7570,j)
    C,p=centre(68129,j)
    a=9*3**o;c=81*3**p
    def one(B,s):
        return (s,(B+s)//2) if (B+s)%2==0 else (3*s,(3*(B+s)+1)//2)
    return one(A,a),one(C,c)
if __name__=='__main__':
    for j in (85,86):
        a=centre(7570,j);b=centre(68129,j)
        print('j',j,'(centre, odd steps)',a,b,'one step later',forms(j))
        assert a[0]==b[0]==(2 if j==85 else 1)
        assert a[1]==46 and b[1]==40
        (m,r),(n,s)=forms(j)
        assert m==81*n and m%2 and n%2
        assert (m,n)==((3**49,3**45) if j==85 else (3**48,3**44))
        assert r==(m+(7 if j==85 else 1))//2 and s==(n+(7 if j==85 else 1))//2
