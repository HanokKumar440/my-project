# 🏋️ Gym Workout Data Analysis

## 📌 Project Overview

This project focuses on analyzing workout data using Excel to track training performance, intensity, and workout balance. The goal is to transform raw gym data into meaningful insights using data cleaning, feature engineering, and pivot table analysis.

---

## 📊 Dataset Details

* Total Records: 400+
* Total Columns: 12
* Key Fields:

  * Exercise Name
  * Workout Type (Push/Pull/Legs)
  * Muscle Group
  * Sets, Reps, Weight (kg)
  * Duration & Calories Burned
  * RPE (Rate of Perceived Exertion)

---

## 🧹 Data Cleaning (Excel)

* Removed duplicate entries using unique workout identifiers
* Filtered out blank and invalid exercise records
* Standardized categorical values (Workout Type, Muscle Group)
* Ensured correct data types for numerical columns

---

## ⚙️ Feature Engineering

* Created a new column:

  * **Volume = Sets × Reps × Weight**
* Enabled better measurement of total workload per exercise

---

## 📊 Pivot Table Analysis

### 🔹 Master Pivot

* Summarized:

  * Total Volume per Exercise
  * Average Weight Lifted
  * Average RPE
* Helped identify top-performing exercises and intensity levels

---

### 🔹 Sub-Pivots

#### 📅 Weekly Progress

* Tracked total training volume over time
* Observed gradual increase → indicates progressive overload

#### 💪 Muscle Group Analysis

* Compared total workload across muscle groups
* Found higher volume contribution from lower body exercises

#### ⚖️ Workout Type Distribution

* Analyzed Push vs Pull vs Legs balance
* Training split was relatively balanced

#### 🔥 Intensity Analysis (RPE)

* Most exercises fall within RPE range of 7–8
* Indicates moderate to high training intensity

---

## 📈 Key Insights

* Leg exercises (Squat, Deadlift, Leg Press) contributed highest volume
* Training intensity remained consistent across sessions
* Progressive overload pattern observed over time
* Balanced workout distribution
