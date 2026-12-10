import sys

light = sys.stdin.readline().strip()

if light == "green":
    print("proceed")
elif light == "yellow":
    print("prepare to stop")
elif light == "red":
    print("stop")
else:
    print("proceed with caution")
