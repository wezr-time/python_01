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

    def get_name(self) -> None:
        return self._name


class Flower(Plant):
    def __init__(self,  name: str, height: float,
                 age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color: str = color
        self._bloom: bool = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if (self._bloom is False):
            print(f" {self._name.capitalize()} has not bloomed yet")
        else:
            print(f" {self._name.capitalize()} is blooming beautifully!")

    def bloom(self) -> None:
        self._bloom = True


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter: float = trunk_diameter * 1.0

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter * 1.0}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self._name.capitalize()} now produces", end=' ')
        print(f"a shade of {self._height}cm long", end=' ')
        print(f"and {self._trunk_diameter}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, harvest_season: str,
                 nutritional_value: int) -> None:
        super().__init__(name, height, age)
        self._harvest_season: str = harvest_season.capitalize()
        self._nutritional_value: int = nutritional_value

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season}")
        print(f" Nutritional value: {self._nutritional_value}")

    def age(self) -> None:
        super().age()
        self._nutritional_value += 1


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("rose", 15, 10, "red")
    rose.show()
    print(f"[asking the {rose.get_name()} to bloom]")
    rose.bloom()
    rose.show()
    print("")
    print("=== Tree")
    tree = Tree("oak", 200, 365, 5)
    tree.show()
    print(f"[asking the {tree.get_name()} to produce shade]")
    tree.produce_shade()
    print("")
    print("=== Vegetable")
    veg = Vegetable("tomato", 5, 10, "april", 0)
    veg.show()
    print(f"[make {veg.get_name()} grow and age for 20 days]")
    for i in range(1, 21):
        veg.grow(2.1)
        veg.age()
    veg.show()
