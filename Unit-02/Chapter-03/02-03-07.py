angle1 = int(input())
angle2 = int(input())
angle3 = int(input())

total = angle1 + angle2 + angle3

if total == 180 and angle1 > 0 and angle2 > 0 and angle3 > 0:
    print("valid triangle")
else:
    print("not a valid triangle")
