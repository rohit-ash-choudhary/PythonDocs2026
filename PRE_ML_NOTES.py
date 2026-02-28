🔵 PART 1 — TYPES OF DATA (FIRST STEP ALWAYS)

Before doing anything, identify data type:

Type	Example
Numerical	Age, Salary
Categorical	City, Gender
Ordinal	Education (Low, Medium, High)
Binary	Yes / No

Because handling depends on type.

🔵 PART 2 — MISSING VALUES
🔹 Numerical Missing Values
Situation	Best Method
Normal data	Mean
Outliers present	Median
Time series	Forward fill
Pattern exists	ML prediction
🔹 Categorical Missing Values
Situation	Best Method
Most common class exists	Mode
Missing is meaningful	Add new category ("Unknown")
Pattern exists	Predict using model

Example:

City:

Delhi, Mumbai, NaN, Delhi

Mode = Delhi
Replace with Delhi ✅

OR

Delhi, Mumbai, Unknown

Use Unknown if missing means something.

🔵 PART 3 — OUTLIERS
❓ What is Outlier?

A value that is too far from normal range

Example:

Salary = 40k, 50k, 55k, 60k, 500k ❌

500k = Outlier

🔹 How to Detect Outliers?
1. IQR Method (Most Used)

Step 1:

Find Q1 & Q3

Q1 = 25%
Q3 = 75%

Step 2:

IQR = Q3 - Q1

Step 3:

Lower = Q1 - 1.5 * IQR
Upper = Q3 + 1.5 * IQR

Anything outside = Outlier

2. Z-Score Method
Z = (X - Mean) / Std

If:

Z > 3  OR  Z < -3

Then → Outlier

🔹 What To Do With Outliers?
Situation	Action
Error data	Remove
Real rare case	Keep
Skewing model	Cap
Heavy ML use	Transform
Methods

✔ Remove
✔ Replace with median
✔ Cap (Winsorization)

Example:

500k → replace with 95th percentile
🔵 PART 4 — FEATURE ENGINEERING
🔹 For Numerical Data

✔ Binning

Age → Young / Adult / Senior

✔ Log Transform (for skewed data)

Salary → log(Salary)

✔ Interaction

Income per Year = Salary / Experience
🔹 For Categorical Data
Label Encoding

Use when order exists:

Low → 1
Medium → 2
High → 3

Example: Education

One Hot Encoding

Use when NO order exists:

City:

Delhi → [1,0,0]
Mumbai → [0,1,0]

Target Encoding (Advanced)

Replace category with mean target.

Used when many categories.

🔵 PART 5 — SCALING

Use scaling when:

✔ Distance-based models
✔ Gradient-based models

Use StandardScaler when:

Normal data

Logistic Regression

SVM

Neural Networks

Use MinMaxScaler when:

Deep learning

Image models

Use RobustScaler when:

Outliers exist

🔵 PART 6 — WHEN NOT TO SCALE?

Do NOT scale for:

✔ Decision Trees
✔ Random Forest
✔ XGBoost

They don't care about magnitude.

🔵 PART 7 — FULL DECISION GUIDE
Problem	Solution
Missing numeric	Mean / Median
Missing categorical	Mode / Unknown
Outliers present	Median / RobustScaler
Categorical ordered	Label Encoding
Categorical unordered	One Hot
Skewed data	Log transform
High cardinality	Target Encoding
🔵 PART 8 — MODEL TRAINING

Split:

Train = Learn
Test = Evaluate

Then train:

model.fit(X_train, y_train)
🔵 PART 9 — PREDICTION

Always apply SAME pipeline:

Missing handling
↓
Encoding
↓
Scaling
↓
Predict

Never skip.

🔥 FINAL REAL-WORLD FLOW
Raw Data
↓
Handle Missing
↓
Detect Outliers
↓
Treat Outliers
↓
Encode Categorical
↓
Feature Creation
↓
Scaling (if needed)
↓
Train Model
↓
Predict
🧠 INDUSTRY TIP

Data cleaning = 70% work
Model = 30%
