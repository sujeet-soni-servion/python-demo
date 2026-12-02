# Import a whole module
import math
print(math.sqrt(625)) # Output: 25.0

# Import specific names
from datetime import date
print(date.today().year) # Output: 2026

# Import with a short aliases
import statistics as st
print(st.mean([1, 2, 3, 4, 5])) # Output: 3