
rooms = ['Dirty', 'Dirty']

for i in range(2):
    print("Room", i+1)
    if rooms[i] == 'Dirty':
        rooms[i] = 'Clean'
        print("Cleaned")

print(rooms)
