class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def start(self):
        return f"engine with {self.horsepower} HP starts"

class Car:
    def __init__(self, model, horsepower):
        self.model = model
        self.engine = Engine(horsepower)

    def start_car(self):
        return f"{self.model}: {self.engine.start()}"

    def __del__(self):
        print(f"{self.model} is destroyed, so the engine got destroyed automatically")

class Driver:
    def __init__(self, name, car):
        self.name = name
        self.car = car  
        
    def drive(self):
        return f"{self.name} drives the {self.car.model}"

car1 = Car("BMW", 300)
driver1 = Driver("Houcine", car1)

print(driver1.drive())
print(car1.start_car())

print("deleting car...")
del car1

print(driver1.name, "is still alive")
