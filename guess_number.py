import random


def main() -> None:
    print("欢迎来到猜数字小游戏！")
    print("我已经想好了一个 1 到 100 之间的数字。")

    target = random.randint(1, 100)
    attempts = 0

    while True:
        user_input = input("请输入你猜的数字：").strip()

        if not user_input:
            print("输入不能为空，请重新输入。")
            continue

        if not user_input.isdigit():
            print("请输入有效的整数。")
            continue

        guess = int(user_input)

        if guess < 1 or guess > 100:
            print("请输入 1 到 100 之间的数字。")
            continue

        attempts += 1

        if guess < target:
            print("猜小了，再试试！")
        elif guess > target:
            print("猜大了，再试试！")
        else:
            print(f"恭喜你，猜对了！一共猜了 {attempts} 次。")
            break


if __name__ == "__main__":
    main()
