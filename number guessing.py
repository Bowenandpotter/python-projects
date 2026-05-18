import random

print("🎲 欢迎来到猜数字游戏！")
number = random.randint(1, 100)  # 随机生成一个 1~100 的数字
attempts = 0

while True:
    guess = int(input("请输入你猜的数字 (1~100): "))
    attempts += 1
    if guess < number:
        print("太小啦！试着猜大一点。")
    elif guess > number:
        print("太大啦！试着猜小一点。")
    else:
        print(f"恭喜你，猜对了！答案是 {number} 🎉")
        print(f"你一共猜了 {attempts} 次。")
        break