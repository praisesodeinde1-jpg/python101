import time
zoo= ['dog', 'goat', 'bird', 'vulture', 'lion', 'fish','rat', 'Lizard', 'monkey']
print(f"There are {len(zoo)} animals in the zoo")

for animals in zoo:
    time.sleep(1)
    if animals in ['rat', 'Lizard', 'vulture']:
        print(f"I don't like {animals}.")
        zoo.remove(animals)
        time.sleep(1)
        print(f"Removing {animals}..")
        time.sleep(1)
    else:
        print(f"I like {animals}..")

print(f"There are now {len(zoo)} animals in the zoo..")

