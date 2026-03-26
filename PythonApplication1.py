driver=str(input("Enter drive name:"))
dest=str(input("Enter destination:"))
dis=float(input("Enter distance(km):"))
fuelc=float(input("Enter fuel consumption(L/100km):"))
fuelp=float(input("Enter fuel price:"))
fuelcost=fuelc/100*dis*fuelp
trip=''
if dis<100:
    trip='Short trip'
elif dis>=100 and dis<500:
    trip='Mid trip'
else:
    trip='Long trip'
i=100.0
priceb=0.0
while i<dis:
    priceb+=fuelc*fuelp
    print(i,"km", priceb)
    i+=100
print("Driver:", driver)
print("Destination", dest)
print("Distance", dis)
print("Fuel consumption", fuelc)
print("Trip type", trip)
print("Fuel cost", fuelcost)
print("Upper", dest.upper())
print("Lower", dest.lower())
print("Name length:", len(dest))
print("Count a:", dest.lower().count('a'))