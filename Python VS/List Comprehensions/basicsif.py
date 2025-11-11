temps = [291, 434, 840, 5530, -999]

new_temps = [temp / 10 for temp in temps if temp != -999 ]

print(new_temps)
