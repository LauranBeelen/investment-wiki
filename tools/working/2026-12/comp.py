def fv(m, r, years, mode="monthly"):
    if mode == "monthly":
        i = r/12; n = years*12
        return m*((1+i)**n-1)/i
    else:
        i=(1+r)**(1/12)-1; n=years*12
        return m*((1+i)**n-1)/i
print("Tilbury23 250@8% 42y", fv(250,.08,42), fv(250,.08,52))
print("Billy 200@10% 40y", fv(200,.10,40), "Phil 300 30y", fv(300,.10,30))
b10 = fv(200,.10,10); print("Billy 10y then 30y growth", b10, b10*(1+.10/12)**360)
def years_to(target, m, r, start=0):
    i=r/12; v=start; n=0
    while v<target:
        v=v*(1+i)+m; n+=1
    return n/12
for r in (.08,.10):
    t=0; prev=0
    for k in range(1,11):
        y=years_to(k*100000,1000,r)
        print(r,k*100, round(y-prev,2), round(y,2)); prev=y
print("Crosshill 1000/mo 25y @9%", fv(1000,.09,25), fv(1000,.09,25,"annual"))
print("Yang 500/mo 35y @8,10", fv(500,.08,35), fv(500,.10,35))
print("Yang 1000@10% 2y,20y", 1000*1.1**2, 1000*1.1**20)
print("host 100@10% 40y", 100*1.1**40)
print("IW 10000@10%", [round(10000*1.1**y) for y in (5,10,20,30,40)])
print("IW +200/mo 30,40", 10000*1.1**30+fv(200,.10,30), 10000*1.1**40+fv(200,.10,40), 10000*(1+.1/12)**360+fv(200,.10,30),10000*(1+.1/12)**480+fv(200,.10,40))
print("3500 20y@10%", 3500*1.1**20)
