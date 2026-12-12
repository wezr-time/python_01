class Plant:
    class State():
        def __init__(self) -> None:
            self._grow = 0
            self._show = 0
            self._age = 0

        def update_age(self) -> None:
            self._age += 1

        def update_show(self) -> None:
            self._show += 1

        def update_grow(self) -> None:
            self._grow += 1

        def diplay_stats(self) -> None:
            print(f"Stats: {self._grow} grow, {self._age} age,", end=' ')
            print(f"{self._show} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._height: float = height * 1.0
        self._age_in_days: int = age
        self._stats: Plant.State = self.State()

    def show_stats(self) -> None:
        self._stats.diplay_stats()

    def show(self) -> None:
        print(f"{self._name.capitalize()}: {self._height * 1.0}cm,", end=" ")
        print(f"{self._age_in_days} days old")
        self._stats._show += 1

    def grow(self, default_grow: float = 0.8) -> None:
        self._height = round(self._height + default_grow, 1)
        self._stats._grow += 1

    def age(self) -> None:
        self._age_in_days += 1
        self._stats._age += 1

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

    def get_name(self) -> str:
        return self._name

    @staticmethod
    def is_older_than_uear(age: int):
        if (age <= 365):
            return False
        return True

    @classmethod
    def anonymous_plant(cls) -> "Plant":
        return cls("Unkown plant", 0, 0)


def display_stats(plant: "Plant") -> None:
    print(f"[statistics for {plant.get_name().capitalize()}]")
    plant.show_stats()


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


class Seed(Flower):
    def __init__(self,  name: str, height: float,
                 age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self._seeds: int = 0

    def bloom(self):
        super().bloom()
        self._seeds = 42

    def show(self):
        super().show()
        print(f" Seeds: {self._seeds}")


class Tree(Plant):
    class State(Plant.State):
        def __init__(self):
            super().__init__()
            self._shade: int = 0

        def update_shade(self):
            self._shade += 1

        def diplay_stats(self):
            super().diplay_stats()
            print(f" {self._shade} shade")

    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter: float = trunk_diameter * 1.0
        self._stats: Tree.State = self.State()

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self._trunk_diameter * 1.0}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self._name.capitalize()} now produces", end=' ')
        print(f"a shade of {self._height}cm long", end=' ')
        print(f"and {self._trunk_diameter}cm wide.")
        self._stats.update_shade()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_uear(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_uear(400)}")
    print('')

    print("=== Flower")
    rose = Flower("rose", 15, 10, 'red')
    rose.show()
    display_stats(rose)
    print(f"[asking the {rose.get_name()} to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    display_stats(rose)
    print()

    print("=== Tree")
    tree = Tree("oak", 200, 365, 5)
    tree.show()
    display_stats(tree)
    print(f"[asking the {tree.get_name()} to produce shade]")
    tree.produce_shade()
    display_stats(tree)
    print()

    print("=== Seed")
    seed = Seed("sunflower", 80, 45, "yellow")
    seed.show()
    print(f"[make {seed.get_name()} grow, age and bloom]")
    seed.grow(30)
    seed.age()
    seed.bloom()
    seed.show()
    display_stats(seed)
    print()

    print("=== Anonymous")
    anonymous_plant = Plant.anonymous_plant()
    anonymous_plant.show()
    display_stats(anonymous_plant)
