import math
import random
from datetime import date
from pathlib import Path

print(math.sqrt(625)) # Output: 25.0
print(random.randint(1, 10)) # Output: Random integer between 1 and 10
print(date(2026, 12, 3).strftime("%d %b %Y")) # Output: 03 Dec 2026

p = Path("notes.txt")
p.write_text("This is a sample note.", encoding="utf-8") # Write text to the file
print(p.read_text(encoding="utf-8")) # Read text from the file