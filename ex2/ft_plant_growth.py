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
    rose = Plant("rose", 25.0, 30)
    print("=== Garden Plant Growth ===")
    start_grow = rose.height
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()
    print(f"Growth this week: {round(rose.height - start_grow, 1)}cm")
