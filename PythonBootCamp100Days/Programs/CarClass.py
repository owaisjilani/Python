class Car:
    def __init__(self, make="Hyundai", model="i20", year=2026):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def method_inside_class(self):
        print("This is method inside class "+self.make)

def method_outside_class(self):
    print("Car Model is: " + self.model)

c=Car()
c.method_inside_class()
method_outside_class(c)
