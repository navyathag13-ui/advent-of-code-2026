from pathlib import Path
from collections import Counter

# Switch to "input.txt" once the example gives 186276
filename = "input.txt"

path = Path(__file__).parent / filename
lines = path.read_text().strip().splitlines()

#part one

numbers = [int(line) for line in lines]
counts = Counter(numbers)
top3 = counts.most_common(3)
answer = top3[0][0] * top3[1][0] * top3[2][0]
print(f"Answer: {answer}")

#part two
less3 = counts.most_common()[:-4:-1]
answer2 = less3[0][0] * less3[1][0] * less3[2][0]
print(f"Answer: {answer2}")