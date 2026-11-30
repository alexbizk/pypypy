def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    for data in ["25", "abc"]:
        print(f"Input data is '{data}'")
        try:
            print(f"Temperature is now {input_temperature(data)}°C")
        except ValueError as error:
            print(f"Caught input_temperature error: {error}")
            # 当 int("abc") 失败时，Python 把这个 ValueError 异常对象赋给变量 error。
            # 在 f-string 中写 {error}，就会把它转换成文字并插入字符串。
        print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    print()
    test_temperature()
