class Computer:
    def __init__(self, brand, cpu, ram, storage):
        self.brand = brand
        self.cpu = cpu
        self.ram = ram
        self.storage = storage

    def computer_info(self):
        print(f"Computer: {self.brand}")
        print(f"Cpu: {self.cpu}")
        print(f"Ram: {self.ram}")
        print(f"Storage: {self.storage}")

computer1 = Computer("Dell", "i5 13gen", "16gb", "512gb")
computer2 = Computer("Acer", "i7 13gen", "32gb", "512gb")
computer3 = Computer("HP", "i5 11gen", "8gb", "512gb")
computer4 = Computer("Dell", "i9 13gen", "64gb", "1024gb")

computer3.computer_info()

print(type(computer2))