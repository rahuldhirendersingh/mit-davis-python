class Car:
    def __init__(self, brand, model, color, engine, price):
        self.brand = brand
        self.model = model
        self.color = color
        self.engine = engine
        self.price = price
    
    def car_details(self):
        print(f"Car: {self.brand} {self.model}")
        print(f"Color: {self.color}")
        print(f"Engine: {self.engine}")
        print(f"Price: {self.price}")

car1 = Car("Audi", "A8", "Red", "v8 Petrol", 10000000)
car2 = Car("BMW", "M5", "Matte", "v12 Petrol", 26000000)
car3 = Car("Ford", "Mustang", "Red", "v6 Diesel", 13000000)

# Car.car_details(car3)
car1.car_details()