class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name.capitalize()
        self.height: float = height
        self.age: int = age

    def show(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")
    plant_1 = Plant("rose", 25, 30)
    plant_2 = Plant("sunflower", 80, 45)
    plant_3 = Plant("cactus", 15, 120)
    plant_1.show()
    plant_2.show()
    plant_3.show()
