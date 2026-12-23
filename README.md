# Parkinson's Disease Classification and Privacy

University Machine Learning project based on keystroke dynamics (how people type).

## Goals

1. **Classification:** predict whether a person has Parkinson's disease from their keystroke data.
2. **Privacy:** evaluate the classifier with a **membership inference attack**, which tries to guess whether a given person's data was used to train the model.

## Dataset

[Tappy Keystroke Data](https://physionet.org/content/tappy/1.0.0/) (PhysioNet). It contains user profiles and timing measurements for each key press, such as hold time, latency and flight time.

The data is not included in this repository. Download it and arrange it like this:

```
Data/
├── Archived-users/Archived users/   # one profile per user
└── Archived-Data/Tappy Data/        # keystroke files
```

## How to run

```bash
pip install pandas matplotlib
python script.py
```

## Status

Work in progress. The script currently explores one keystroke file (first rows, basic statistics and a histogram of hold times). The classifier and the attack are not implemented yet.
