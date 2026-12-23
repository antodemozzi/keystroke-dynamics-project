##goal of the project :Parkinson's disease classification and privacy: use the Tappy Keystroke dataset containing keystroke dynamics
#to classify if individuals have Parkinson’s disease, and evaluate the classifier’s privacy using a membership inference attack.

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

# Load one keystroke file as an example (tab separated, without header)
file = sorted(Path("Data/Archived-Data/Tappy Data").glob("*.txt"))[0]
columns = ["UserKey", "Date", "Timestamp", "Hand", "HoldTime", "Direction", "LatencyTime", "FlightTime"]
data = pd.read_csv(file, sep="\t", header=None, names=columns, usecols=range(8), low_memory=False)

# Some rows are corrupted: turn the timings into numbers (bad values become NaN, i.e. missing)
for column in ["HoldTime", "LatencyTime", "FlightTime"]:
    data[column] = pd.to_numeric(data[column], errors="coerce")

# Look at the first rows and at the basic statistics of the timings (in ms)
print(data.head())
print(data.describe())

# Histogram of how long each key is held down
data["HoldTime"].hist(bins=50)
plt.xlabel("Hold time (ms)")
plt.ylabel("Number of key presses")
plt.show()
