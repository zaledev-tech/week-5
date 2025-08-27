# Base Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


# Derived Class (Inheritance)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Call parent constructor
        self.storage = storage
        self.battery = battery

    def call(self, contact):
        print(f"📞 Calling {contact} using {self.device_info()}...")

    def charge(self, percent):
        self.battery += percent
        if self.battery > 100:
            self.battery = 100
        print(f"🔋 {self.device_info()} charged to {self.battery}%")

    def phone_info(self):
        return f"{self.device_info()} | Storage: {self.storage}GB | Battery: {self.battery}%"


# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S23", 256, 75)
phone2 = Smartphone("Apple", "iPhone 14", 128, 50)

# Using methods
print(phone1.phone_info())
phone1.call("Alice")
phone1.charge(15)

print(phone2.phone_info())
phone2.call("Bob")
