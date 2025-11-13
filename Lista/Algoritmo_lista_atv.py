cars = ["celica","civic","skyline","fairladyZ","civic","corolla","civic","integra","civic","civic"]

for i in range(len(cars)):
    if "civic" in cars:
        cars.remove("civic")

print(cars)