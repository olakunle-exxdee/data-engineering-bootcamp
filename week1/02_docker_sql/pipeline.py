import sys

import pandas as pd

print(sys.argv)

day = sys.argv[1]

s = pd.Series([1, 3, 5])
print(s, f"job finished for {day}")
