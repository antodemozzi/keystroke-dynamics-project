import pandas as pd

# Load each CSV into a variable and print the data.
demographics = pd.read_csv(r"Data\demographics.csv")
fixed_text = pd.read_csv(r"Data\fixed-text.csv")
free_text = pd.read_csv(r"Data\free-text.csv")

print(demographics)
print(fixed_text)
print(free_text)

