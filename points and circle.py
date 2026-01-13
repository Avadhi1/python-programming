xc = float(input("Enter x-coordinate of center: "))
yc = float(input("Enter y-coordinate of center: "))
r = float(input("Enter radius: "))

x = float(input("Enter x-coordinate of point: "))
y = float(input("Enter y-coordinate of point: "))

distance_squared = (x - xc)**2 + (y - yc)**2
radius_squared = r**2

if distance_squared < radius_squared:
    print("Point lies inside the circle")
elif distance_squared == radius_squared:
    print("Point lies on the circle")
else:
    print("Point lies outside the circle")
