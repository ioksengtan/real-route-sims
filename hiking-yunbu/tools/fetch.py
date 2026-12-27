import math, os, sys, subprocess
def tile(lon,lat,z):
    n=2**z; x=(lon+180)/360*n
    y=(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
    return x,y
out=sys.argv[1]
for z,(lo0,la0,lo1,la1) in [(13,(120.880,23.440,120.980,23.500)),(10,(120.55,23.15,121.35,23.80))]:
    x0,y0=tile(lo0,la1,z); x1,y1=tile(lo1,la0,z)
    for x in range(int(x0),int(x1)+1):
        for y in range(int(y0),int(y1)+1):
            p=f"{out}/{z}_{x}_{y}.png"
            if not os.path.exists(p):
                subprocess.run(["curl","-s","-o",p,f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"])
            print(z,x,y,os.path.getsize(p))
