class Plant:
    class Statistics:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def grow_calls_count(self) -> None:
            self._grow_calls += 1

        def age_calls_count(self) -> None:
            self._age_calls += 1

        def show_calls_count(self) -> None:
            self._show_calls += 1

        def display(self) -> None:
            print(
                f"Stats: {self._grow_calls} grow, "
                f"{self._age_calls} age, "
                f"{self._show_calls} show"
            )

    def __init__(self, name: str, height: float, day_age: int) -> None:
        self.name = name
        self._height = 0.0
        self._day_age = 0
        self.set_height(height)
        self.set_age(day_age)
        self._stat = Plant.Statistics()

    def set_height(self, height: float) -> bool:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            return False
        else:
            self._height = height
            return True

    def set_age(self, day_age: int) -> bool:
        if day_age < 0:
            print(f"{self.name}: Error, age can't be negative")
            return False
        else:
            self._day_age = day_age
            return True

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._day_age

    def show(self) -> None:
        self._stat.show_calls_count()
        print(
            f"{self.name}: {self.get_height():.1f}cm, "
            f"{self.get_age()} days old"
        )

    def grow(self, cm: float) -> None:
        self._stat.grow_calls_count()
        self.set_height(self.get_height() + cm)

    def age(self, day: int) -> None:
        self._stat.age_calls_count()
        self.set_age(self.get_age() + day)

    def show_statistics(self) -> None:
        self._stat.display()

    @staticmethod
    def is_older_than_a_year(age_in_days: int) -> bool:
        return age_in_days > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0, 0)


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        day_age: int,
        color: str
    ) -> None:
        super().__init__(name, height, day_age)
        # 基本信息交给 Plant 设置，颜色由 Flower 自己设置。
        self.color = color
        self.is_blooming = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.is_blooming:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")

    def bloom(self) -> None:
        self.is_blooming = True


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        day_age: int,
        trunk_diameter: float
    ) -> None:
        super().__init__(name, height, day_age)
        self.trunk_diameter = trunk_diameter
        self._shade_calls = 0

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        self._shade_calls += 1
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.get_height():.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )

    def show_statistics(self) -> None:
        super().show_statistics()
        print(f" {self._shade_calls} shade")


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        day_age: int,
        color: str
    ) -> None:
        super().__init__(name, height, day_age, color)
        self.seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self.seeds = 42

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")


def displays_statistics_plant(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.show_statistics()


if __name__ == "__main__":

    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(
        f"Is 30 days more than a year? -> "
        f"{Plant.is_older_than_a_year(30)}"
        )
    print(
        f"Is 400 days more than a year? -> "
        f"{Plant.is_older_than_a_year(400)}"
        )

    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    displays_statistics_plant(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    displays_statistics_plant(rose)

    print("=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    displays_statistics_plant(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    displays_statistics_plant(oak)

    print("=== Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    displays_statistics_plant(sunflower)

    print("=== Anonymous")
    unknown_plant = Plant.create_anonymous()
    unknown_plant.show()
    displays_statistics_plant(unknown_plant)
