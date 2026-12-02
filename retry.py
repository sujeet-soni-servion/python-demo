attempts = 0
while attempts < 5:
    attempts += 1 
    if attempts == 2:
        continue # skip attempt 2
    print("Attempt", attempts)
    if attempts == 4:
        break   # stop early
print("Done after", attempts, "attempts")