def input_temperature(temp_str: str) -> int:
    temp_int = int(temp_str)
    if temp_int > 40:
        raise ValueError(f"{temp_str}°C is too hot for plants (max 40°C)")
    elif temp_int < 0:
        raise ValueError(f"{temp_str}°C is too cold for plants (min 0°C)")
    return temp_int


def test_temperature() -> None:
    for data in ["25", "abc", "100", "-50"]:
        print(f"Input data is '{data}'")
        try:
            print(f"Temperature is now {input_temperature(data)}°C")
        except ValueError as error:
            print(f"Caught input_temperature error: {error}")
        print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    print()
    test_temperature()
