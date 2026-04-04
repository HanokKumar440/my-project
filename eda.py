import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

exercise = pd.read_csv("exercise_analysis.csv")
weekly = pd.read_csv("weekly_analysis.csv")
intensity = pd.read_csv("intensity_analysis.csv")
muscle = pd.read_csv("muscle_analysis.csv")
strength = pd.read_csv("strength_analysis.csv")
workout = pd.read_csv("workout_balance.csv")

print(exercise.info())
print(weekly.info())
print(muscle.info())
print(workout.info())

exercise.columns = exercise.columns.str.lower().str.strip()
weekly.columns = weekly.columns.str.lower().str.strip()
muscle.columns = muscle.columns.str.lower().str.strip()
workout.columns = workout.columns.str.lower().str.strip()

exercise.to_csv("exercise_final.csv", index=False)
weekly.to_csv("weekly_final.csv", index=False)
muscle.to_csv("muscle_final.csv", index=False)
workout.to_csv("workout_final.csv", index=False)

master = exercise.copy()
master.to_csv('master_table.csv', index=False)