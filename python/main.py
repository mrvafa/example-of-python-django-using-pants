class A:
    def run(self, x: int) -> int:
        return x**2


def runner(classes: list[A]) -> None:
    for cls in classes:
        cls.run(x=1)


def main() -> None:
    runner([A() for _ in range(10)])


if __name__ == "__main__":
    main()
