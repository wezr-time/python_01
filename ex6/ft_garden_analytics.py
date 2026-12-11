class Plant:
    class State:
        def __init__(self) -> None:
            self._track_grow: int = 0
            self._track_age: int = 0
            self._track_show: int = 0

        def update_state_age(self) -> None:
            self._track_age += 1

        def update_state_grow(self) -> None:
            self._track_grow += 1

        def update_state_show(self) -> None:
            self._track_show += 1

        def show_statistics(self):
            print(f"Stats: {self._track_grow} grow,", end=' ')
            print(f"{self._track_age} age, {self._track_show} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._height: float = height * 1.0
        self._age_in_days: int = age
        self.state_analysis = self.State()

    def show(self) -> None:
        print(f"{self._name.capitalize()}: {self._height * 1.0}cm,", end=" ")
        print(f"{self._age_in_days} days old")
        self.state_analysis.update_state_show()

    def grow(self, default_grow: float = 0.8) -> None:
        self._height = round(self._height + default_grow, 1)
        self.state_analysis.update_state_grow()

    def age(self, increase_age: int = 1) -> None:
        self._age_in_days += increase_age
        self.state_analysis.update_state_age()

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

    @staticmethod
    def is_less_than_year(age: int) -> bool:
        if (age > 365):
            return True
        return False

    @classmethod
    def anonymous(cls):
        return cls('Unknown plant', 0, 0)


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
    class State(Plant.State):
        def __init__(self):
            super().__init__()
            self._shade: int = 0

        def show_statistics(self):
            super().show_statistics()
            print(f" {self._shade} shade")

        def update_state_shade(self):
            self._shade += 1

    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter: float = trunk_diameter * 1.0
        self.state_analysis = self.State()

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter * 1.0}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self._name.capitalize()} now produces", end=' ')
        print(f"a shade of {self._height}cm long", end=' ')
        print(f"and {self._trunk_diameter}cm wide.")
        self.state_analysis.update_state_shade()


class Seed(Flower):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age, color)
        self._seeds: int = 0

    def show(self):
        super().show()
        print(f" Seeds: {self._seeds}")

    def age(self, increase_age: int = 1):
        super().age(increase_age)
        self._seeds += 42


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print("Is 30 days more than a year? ->", end=' ')
    print(Plant.is_less_than_year(30))
    print("Is 400 days more than a year? ->", end=' ')
    print(Plant.is_less_than_year(400), end='\n\n')

    print("=== Flower")
    rose = Flower("rose", 15, 10, "red")
    rose.show()
    print(f"[statistics for {rose.get_name().capitalize()}]")
    rose.state_analysis.show_statistics()
    print(f"[asking the {rose.get_name()} to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    print(f"[statistics for {rose.get_name().capitalize()}]")
    rose.state_analysis.show_statistics()
    print("")

    print("=== Tree")
    tree = Tree("oak", 200, 365, 5)
    tree.show()
    print(f"[statistics for {tree.get_name().capitalize()}]")
    tree.state_analysis.show_statistics()
    print(f"[asking the {tree.get_name()} to produce shade]")
    tree.produce_shade()
    print(f"[statistics for {tree.get_name().capitalize()}]")
    tree.state_analysis.show_statistics()
    print("")

    print("=== Seed")
    seeds = Seed("Sunflower", 80, 45, "yellow")
    seeds.show()
    print(f"[make {seeds.get_name()} grow, age and bloom]")
    seeds.grow(30)
    seeds.age(20)
    seeds.bloom()
    seeds.show()
    print(f"[statistics for {seeds.get_name()}]")
    seeds.state_analysis.show_statistics()
    print("")

    print("=== Anonymous")
    anonymous_plant = Plant.anonymous()
    anonymous_plant.show()
    print(f"[statistics for {anonymous_plant.get_name()}]")
    anonymous_plant.state_analysis.show_statistics()
