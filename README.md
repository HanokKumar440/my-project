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

---

## 🗄️ SQL Analysis (Data Transformation & Aggregation)
* Imported cleaned dataset into SQL for structured analysis
* Created calculated fields and aggregated tables using:
  * SUM() for total volume
  * AVG() for average weight and RPE
  * COUNT() for workout distribution
* Generated multiple analytical tables:
  * Exercise Analysis → Total volume, avg weight, avg RPE
  * Weekly Analysis → Volume trend over weeks
  * Muscle Analysis → Workload per muscle group
  * Workout Balance → Push/Pull/Legs distribution
  * Intensity Analysis → Average RPE per exercise
  * Used GROUP BY to segment data and replicate scalable pivot-like analysis

---
 
## 🐍 Python (Data Validation & Preparation)
* Loaded SQL output datasets using pandas
* Verified:
  * Data consistency
  * Column formats
  * Aggregated values
* Standardized column names for compatibility:
  * Lowercase formatting
  * Removed spaces
* Exported final structured dataset for visualization:
  * EDA Analysed Sheets for Workout Analysis.xlsx

---    

## 📊 Power BI Dashboard
🔹 Performance Analysis
Visualized total volume per exercise
Identified dominant exercises contributing to workload
🔹 Weekly Progress
Line chart showing training volume over time
Confirmed progressive overload pattern
🔹 Muscle Distribution
Compared workload across muscle groups
Highlighted training imbalances
🔹 Workout Split
Pie chart representing Push/Pull/Legs distribution
Verified balanced training routine
🔹 Intensity (RPE Analysis)
Visualized average RPE per exercise
Most exercises fall within optimal intensity range (7–8)


## 📊 Dashboard Insights
Compound movements dominate total training volume
Consistent upward trend in weekly volume indicates progress
Slight dominance of lower body training observed
Balanced Push/Pull/Legs split maintained
Intensity levels remain within optimal training range


## 🔄 End-to-End Workflow
Excel → SQL → Python → Power BI
Excel → Data cleaning & preparation
SQL → Data transformation & aggregation
Python → Validation & structuring
Power BI → Visualization & insights

---

## 🚀 Project Outcome

This project demonstrates a complete data analytics pipeline, transforming raw workout data into actionable insights. By integrating Excel, SQL, Python, and Power BI, the analysis provides a comprehensive view of training performance, progression, intensity, and balance. The structured approach ensures data accuracy, scalability, and effective visualization, reflecting real-world analytics practices.
