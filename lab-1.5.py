# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
# Provided "AS IS" WITHOUT WARRANTY. See LICENSE.
"""SAHANU Creation Lab. Python 3.10+ standard library. See README.md."""
from pathlib import Path
from math import cos, sin, sqrt, fsum, hypot, pi, tau, isfinite, comb
from fractions import Fraction
import json, csv, argparse, itertools, cmath

def box_of(point):
    """Minimal k >= 0 such that an integer point belongs to [-2**k, 2**k]^n."""
    if not point or not all(type(a) is int for a in point):
        raise ValueError('Provide non-empty integer coordinates')
    return max(0,max(map(abs,point))-1).bit_length()

def rotate(v,i,j,angle):
    """Rotate a sparse coordinate dictionary. Axes start at one."""
    if i==j or any(type(a) is not int or a<1 for a in [*v,i,j]):
        raise ValueError('Use distinct positive integer axes')
    x,y=v.get(i,0.),v.get(j,0.)
    c,s=cos(angle),sin(angle)
    return {**v,i:x*c-y*s,j:x*s+y*c}

def project(v,axes):
    return tuple(v.get(i,0.) for i in axes)

def norm2(v):
    return fsum(x*x for x in v.values())

def section(radius,height):
    if radius<0:raise ValueError('Negative radius')
    return None if abs(height)>radius else sqrt((radius-height)*(radius+height))

def orbit(gm=1.,speed=1.,radius=1.):
    """Massless moon. Positive gravitational parameter. Tangential launch."""
    if not (gm>0 and radius>0 and speed>0 and all(map(isfinite,(gm,speed,radius)))):
        raise ValueError('Use finite positive inputs')
    E=speed**2/2-gm/radius
    return dict(energy=E, bound=E<0, boundary_gm=radius*speed**2/2,
                trajectory='ellipse or circle' if E<0 else 'parabola' if E==0 else 'hyperbola')

def trajectory(gm,speed=1.,radius=1.,steps=3000,dt=.002):
    """Fixed-step RK4. Compare the energy drift with your tolerance."""
    orbit(gm,speed,radius)
    if dt<=0 or steps<0:raise ValueError('Invalid time grid')
    def rhs(state):
        x,y,u,v=state
        f=-gm/hypot(x,y)**3
        return u,v,f*x,f*y
    def add(a,b,h):return tuple(x+h*y for x,y in zip(a,b))
    a=(radius,0.,0.,speed)
    for k in range(steps+1):
        x,y,u,v=a
        yield k*dt,x,y,u,v,(u*u+v*v)/2-gm/hypot(x,y)
        if k==steps:break
        b=rhs(a);c=rhs(add(a,b,dt/2));d=rhs(add(a,c,dt/2));e=rhs(add(a,d,dt))
        a=add(a,[p+2*q+2*r+s for p,q,r,s in zip(b,c,d,e)],dt/6)

def newton(z,degree=5,limit=80,tol=1e-8):
    """z**degree = 1. None means unresolved at this budget."""
    if degree<2 or type(degree) is not int or limit<0 or tol<=0:raise ValueError('Invalid solver settings')
    try:
        for i in range(limit+1):
            f=z**degree-1
            if abs(f)<=tol:return round(cmath.phase(z)*degree/tau)%degree,i
            df=degree*z**(degree-1)
            if abs(df)<=1e-14 or not cmath.isfinite(f) or not cmath.isfinite(df):break
            z-=f/df
    except (OverflowError,ZeroDivisionError):pass
    return None,None

def cycles(hz,window=Fraction(1,110)):
    return Fraction(str(hz))*window

def lorenz(t_max=1.,dt=.001,state=(1.,1.,1.),sigma=10.,rho=28.,beta=8/3):
    """Explicit midpoint integration. Check dt sensitivity before interpreting long runs."""
    def f(x,y,z):return sigma*(y-x),x*(rho-z)-y,x*y-beta*z
    if dt<=0 or t_max<0:raise ValueError('Invalid time')
    for k in range(round(t_max/dt)+1):
        yield (k*dt,*state)
        mid=[a+b*dt/2 for a,b in zip(state,f(*state))]
        state=tuple(a+b*dt for a,b in zip(state,f(*mid)))

def interference(x,y,sources):
    """Each point source has position (sx,sy), amplitude, wavelength and phase."""
    return fsum(a*cos(tau*hypot(x-sx,y-sy)/wl+p) for sx,sy,a,wl,p in sources)

def variants(n=10):
    if n!=10: return {'binary':bin(n),'value':n}
    return {'sum':sum(range(1,5)), 'product':2*5,'pairs':comb(5,2),'squares':1+3**2,
            'decoded_binary':int('1010',2),'edges':[list(p) for p in itertools.combinations(range(5),2)]}

def selfcheck():
    B=10**1000
    assert [box_of((2**k,0,-1)) for k in range(4097)]==list(range(4097))
    assert box_of((0,))==0 and box_of((9,-2))==4
    for axis in (3,4,70,4096,36172828,B,B+1):
        v=rotate({1:0,2:1},2,axis,pi/2)
        assert abs(project(v,[1,2])[1])<1e-14 and abs(norm2(v)-1)<1e-14
        assert project(v,[1,axis])==(0,1.0)
    assert section(1,2) is None and section(1,1)==0
    assert section(5,3)==4 and cycles(220)==2 and cycles(440)==4
    assert orbit(.5)['trajectory']=='parabola' and orbit(.51)['bound']
    assert not orbit(1/3)['bound'] and orbit(.75)['bound']
    assert newton(0)==(None,None)
    assert all(newton(cmath.exp(1j*tau*k/d),d)[0]==k for d in (5,6) for k in range(d))
    assert abs(interference(0,0,[(1,0,1,1,0),(1,0,1,1,pi)]))<1e-12
    assert len(variants()['edges'])==10 and len(set(list(variants().values())[:-1]))==1
    assert all(isfinite(x) for row in lorenz() for x in row)
    return {'boxes_tested':4097,'rotation_axes':7,'largest_axis':'10^1000 + 1','section':4,
            'audio_cycles':[2,4],'Newton_roots_verified':[5,6],'Lorenz_samples':1001,'K5_edges':10}

def run(out):
    out.mkdir(exist_ok=True,parents=True)
    data={'checks':selfcheck(),'orbits':{},'basins':{}}
    with (out/'orbits.csv').open('w',newline='') as fp:
        w=csv.writer(fp);w.writerow(['GM','t','x','y','vx','vy','energy'])
        for g in (1,1/3,.5,.51,.75):
            m=orbit(g);err=0.
            for row in trajectory(g,steps=6500):
                w.writerow([g,*row]);err=max(err,abs(row[-1]-m['energy']))
            assert err<1e-9
            data['orbits'][str(g)]=dict(m,max_energy_drift=err)
    with (out/'projections.csv').open('w',newline='') as fp:
        w=csv.writer(fp);w.writerow(['dimension','phase','turn','x1','x2','xD','radius_squared'])
        for d in (10**1000,10**1000+1):
            for i,j in itertools.product(range(121),range(19)):
                t=tau*i/120;p=pi*j/36
                v=rotate({1:cos(t),2:sin(t)},2,d,p)
                assert abs(norm2(v)-1)<1e-14
                w.writerow(['10^1000'+(' + 1' if d%10 else ''),t,p,*project(v,[1,2,d]),norm2(v)])
    for d in [5,6]:
        bins=[0]*(d+1)
        with (out/f'newton{d}.csv').open('w',newline='') as fp:
            w=csv.writer(fp);w.writerow(['x','y','root','steps'])
            for i,j in itertools.product(range(129),repeat=2):
                x=(i-64)/40;y=(j-64)/40
                r,k=newton(complex(x,y),d)
                bins[-1 if r is None else r]+=1;w.writerow([x,y,r,k])
        data['basins'][str(d)]={'counts':bins[:-1],'unresolved':bins[-1]}
    with (out/'sunsets.csv').open('w',newline='') as fp:
        w=csv.writer(fp);w.writerow(['time_seconds_after_18h00','upper_A','upper_B'])
        for k in range(450):w.writerow([k*2,39*(8-k/30),39*(14-k/30)])
    data['sunset_design']={'time_scale':60,'minutes_after_18h00':[8,14],'gap_minutes':6}
    data['Mahadecu_example']=variants()
    (out/'results.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
    return data

if __name__=='__main__':
    parser=argparse.ArgumentParser(description='SAHANU. Run local experiments or import the functions to design your own.')
    parser.add_argument('--out',type=Path,help='Generate a fresh CSV and JSON evidence set in this directory')
    parser.add_argument('--test',action='store_true',help='Run the numerical checks')
    args=parser.parse_args()
    if args.out or args.test:
        if not __debug__:raise SystemExit('Run Python without -O so assertions are active.')
        print(json.dumps(run(args.out) if args.out else selfcheck(),indent=2))
    else:
        print("SAHANU is an open mathematical lab. For AI-guided discovery, attach SAHANU-START.txt to a chat and ask to start. For developer checks use --test; for historical baseline data use --out. Import lab.py to design your own experiments.")
