class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name: str = name.capitalize()
        self.height: float = height
        self.age_in_days: int = age

    def show(self) -> None:
        print(f"{self.name}: {self.height * 1.0}cm,", end=' ')
        print(f"{self.age_in_days} days old")

    def grow(self, default_grow: float = 0.8) -> None:
        self.height = round(self.height + default_grow, 1)

    def age(self) -> None:
        self.age_in_days += 1


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose = Plant("rose", 25.0, 30)
    oak = Plant("oak", 200.0, 365)
    cactus = Plant("cactus", 5.0, 90)
    sunflower = Plant("sunflower", 80.0, 45)
    fern = Plant("fern", 15.0, 120)

    print("Created:", end=" ")
    rose.show()
    print("Created:", end=" ")
    oak.show()
    print("Created:", end=" ")
    cactus.show()
    print("Created:", end=" ")
    sunflower.show()
    print("Created:", end=" ")
    fern.show()
