class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._height: float = height * 1.0
        self._age_in_days: int = age

    def show(self) -> None:
        print(f"{self._name.capitalize()}: {self._height * 1.0}cm,", end=" ")
        print(f"{self._age_in_days} days old")

    def grow(self, default_grow: float = 0.8) -> None:
        self._height = round(self._height + default_grow, 1)

    def age(self) -> None:
        self._age_in_days += 1

    def set_height(self, new_height: float) -> None:
        if (new_height < 0):
            print(f"{self._name.capitalize()}: Error,", end=' ')
            print("height can't be negative")
            print("Height update rejected")
            return
        self._height = new_height
        print(f"Height updated: {self._height}cm")

    def set_age(self, new_age: int) -> None:
        if (new_age < 0):
            print(f"{self._name.capitalize()}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._age_in_days = new_age
        print(f"Age updated: {self._age_in_days} days")

    def get_age(self) -> int:
        return self._age_in_days

    def get_height(self) -> float:
        return self._height


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("rose", 15, 10)
    print("Plant created: ", end="")
    rose.show()
    print("")
    rose.set_height(25)
    rose.set_age(30)
    print("")
    rose.set_height(-51)
    rose.set_age(-1)
    print("")
    print("Current state: ", end="")
    rose.show()
