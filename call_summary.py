name = input("Agent name: ")
calls = int(input("Calls handled: "))
target = 40

if calls >= target:
    print(f"Great job, {name}!, Target achieved!")
else:
    print(f"{name}!, {target - calls} calls to go.")