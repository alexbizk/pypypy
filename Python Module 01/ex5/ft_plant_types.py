class Plant:
    def __init__(self, name: str, height: float, day_age: int) -> None:
        self.name = name
        self._height = 0.0
        self._day_age = 0
        self.set_height(height)
        self.set_age(day_age)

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
        print(
            f"{self.name}: {self.get_height():.1f}cm, "
            f"{self.get_age()} days old"
        )

    def grow(self, cm: float) -> None:
        self.set_height(self.get_height() + cm)

    def age(self, day: int) -> None:
        self.set_age(self.get_age() + day)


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

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.get_height():.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        day_age: int,
        harvest_season: str,
        nutritional_per_day: int = 1
    ) -> None:
        super().__init__(name, height, day_age)
        self.harvest_season = harvest_season
        self.nutritional_value = 0
        self.nutritional_per_day = nutritional_per_day

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")

    def age(self, days: int) -> None:
        super().age(days)
        self.nutritional_value += days * self.nutritional_per_day


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5, 10, "April")
    tomato.show()
    day_passed = 20
    print(f"[make tomato grow and age for {day_passed} days]")
    for _ in range(day_passed):
        # 为什么用 _： 这是 Python 程序员的一个约定，意思是"我不需要用这个数字，只是想重复执行几次"。
        tomato.grow(2.1)
        tomato.age(1)
    tomato.show()
