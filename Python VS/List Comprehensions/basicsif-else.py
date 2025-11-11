temps = [291, 434, 840, 5530, -999]

new_temps = [temp / 10 if temp != -999 else 0 for temp in temps ]

print(new_temps)