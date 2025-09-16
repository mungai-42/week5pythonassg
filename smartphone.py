# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"Device: {self.brand} {self.model}"


# Smartphone class inheriting from Device
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Call parent constructor
        self.storage = storage
        self.battery = battery

    def call(self, number):
        print(f"📱 Calling {number} from {self.brand} {self.model}...")

    def charge(self):
        print(f"🔋 Charging {self.brand} {self.model}... Battery now full!")

    def phone_info(self):
        return f"{self.device_info()} | Storage: {self.storage}GB | Battery: {self.battery}mAh"


# Example usage
phone1 = Smartphone("Samsung", "Galaxy S23", 256, 5000)
phone2 = Smartphone("Apple", "iPhone 14", 128, 3900)

print(phone1.phone_info())
phone1.call("123-456-789")
phone2.charge()
