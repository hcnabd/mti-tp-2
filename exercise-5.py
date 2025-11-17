class Vehicle:
    def start_engine(self):
        pass

    def stop_engine(self):
        pass

class Car(Vehicle):
    def start_engine(self):
        return "car goes vrooooommmm"

    def stop_engine(self):
        return "car engine stopped"

class Bike(Vehicle):
    def start_engine(self):
        return "bike goes 3an 3an 3aaaan"

    def stop_engine(self):
        return "bike engine stopped"

class Truck(Vehicle):
    def start_engine(self):
        return "truck goes brmmmmm"
    def stop_engine(self):
        return "truck engine stopped"

vehicles = [Car(), Bike(), Truck()]

for v in vehicles:
    print(v.start_engine())
    print(v.stop_engine())
    print()

def create_vehicle(kind):
    if kind == "car":
        return Car()
    elif kind == "bike":
        return Bike()
    elif kind == "truck":
        return Truck()
    else:
        print("unknown vehicle type")
        return None


v1 = create_vehicle("car")
v2 = create_vehicle("truck")

print(v1.start_engine())
print(v2.start_engine())
