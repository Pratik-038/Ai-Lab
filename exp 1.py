
# Simple Reflex Agent - Vacuum Cleaner

room = {
    'A': 'Dirty',
    'B': 'Dirty'
}

location = 'A'

for i in range(4):

    print("Current Location:", location)
    print("Room Status:", room[location])

    if room[location] == 'Dirty':
        print("Action: Suck")
        room[location] = 'Clean'

    elif location == 'A':
        print("Action: Move Right")
        location = 'B'

    else:
        print("Action: Move Left")
        location = 'A'

    print("------------------")

print("Final Room Status:", room)
