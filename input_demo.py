name=input("Enter your name: ")
calls_text=input("Calls handled today: ")

calls=int(calls_text)
target=40

print(f"Hello, {name}!")
print(f"You need {target - calls} more calls")
