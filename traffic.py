import time

while True:
    print("🔴 RED LIGHT - STOP")
    for i in range(5, 0, -1):
        print("Red:", i)
        time.sleep(1)

    print("\n🟢 GREEN LIGHT - GO")
    for i in range(5, 0, -1):
        print("Green:", i)
        time.sleep(1)

    print("\n🟡 YELLOW LIGHT - WAIT")
    for i in range(5, 0, -1):
        print("Yellow:", i)
        time.sleep(1)

    print("\nCycle Restarting...\n")
    time.sleep(2)