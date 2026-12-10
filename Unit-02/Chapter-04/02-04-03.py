height1 = int(input())
height2 = int(input())
height3 = int(input())

if height1 >= height2 and height1 >= height3:
    print(height1)
elif height2 >= height1 and height2 >= height3:
    print(height2)
else:
    print(height3)
