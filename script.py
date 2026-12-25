##goal of the project :Parkinson's disease classification and privacy: use the Tappy Keystroke dataset containing keystroke dynamics
#to classify if individuals have Parkinson’s disease, and evaluate the classifier’s privacy using a membership inference attack.

from pathlib import Path
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# ---------- 1. DATA LOADING ----------

# Keystroke files: one row per key press (tab separated, no header)
columns = ["UserKey", "Date", "Timestamp", "Hand", "HoldTime", "Direction", "LatencyTime", "FlightTime"]
tables = []
for file in Path("Data/Archived-Data/Tappy Data").glob("*.txt"):
    # Read everything as text and skip corrupted lines
    tables.append(pd.read_csv(file, sep="\t", header=None, names=columns, usecols=range(8),
                              dtype=str, on_bad_lines="skip", encoding_errors="replace"))
keys = pd.concat(tables)

# Labels: each user profile says if the person has Parkinson's (1) or not (0)
labels = {}
for file in Path("Data/Archived-users/Archived users").glob("User_*.txt"):
    user_id = file.stem.replace("User_", "")
    labels[user_id] = int("Parkinsons: True" in file.read_text())

# ---------- 2. CLEANING ----------

# Convert the timings to numbers; unreadable values become NaN (missing)
features = ["HoldTime", "LatencyTime", "FlightTime"]
for column in features:
    keys[column] = pd.to_numeric(keys[column], errors="coerce")

# One row per person: the median of each timing (the median ignores extreme values)
data = keys.groupby("UserKey")[features].median()

# Add the label and drop people without a profile or without valid timings
data["Parkinsons"] = data.index.map(labels)
data = data.dropna()

# ---------- 3. SPLITTING ----------

# 80% of the people to train, 20% to test; stratify keeps the same class proportion in both.
# random_state fixes the random split, so the result is the same at every run
X_train, X_test, y_train, y_test = train_test_split(
    data[features], data["Parkinsons"], test_size=0.2, stratify=data["Parkinsons"], random_state=42)

# ---------- 4. TRAINING ----------

model = LinearRegression()
model.fit(X_train, y_train)

# ---------- 5. EVALUATION ----------

# Linear regression outputs a number: 0.5 or more means "has Parkinson's"
predictions = model.predict(X_test) >= 0.5

# Accuracy = fraction of correct answers on people never seen during training
accuracy = (predictions == y_test).mean()

# Baseline = accuracy obtained by always answering "has Parkinson's"
baseline = y_test.mean()

print("People used:", len(data), "- train:", len(X_train), "- test:", len(X_test))
print("Model accuracy:   ", round(accuracy, 2))
print("Baseline accuracy:", round(baseline, 2))
