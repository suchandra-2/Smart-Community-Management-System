from sklearn.linear_model import LinearRegression
import numpy as np


# ============================================================
# SMART COMMITTEE COLLECTION PREDICTION MODEL
# ============================================================


# Historical monthly collection data
# Month 1 = ₹500
# Month 2 = ₹1200
# Month 3 = ₹1800
# Month 4 = ₹2600
# Month 5 = ₹3500

months = np.array([
    [1],
    [2],
    [3],
    [4],
    [5]
])


collected_amount = np.array([
    500,
    1200,
    1800,
    2600,
    3500
])


# ============================================================
# CREATE MACHINE LEARNING MODEL
# ============================================================

model = LinearRegression()


# ============================================================
# TRAIN THE MODEL
# ============================================================

model.fit(
    months,
    collected_amount
)


# ============================================================
# PREDICT NEXT MONTH
# ============================================================

next_month = np.array([
    [6]
])


prediction = model.predict(
    next_month
)


# ============================================================
# DISPLAY RESULT
# ============================================================

print()
print("==============================================")
print(" SMART COMMITTEE COLLECTION PREDICTION")
print("==============================================")

print()

print(
    "Historical collections:"
)

print(
    "Month 1 : ₹500"
)

print(
    "Month 2 : ₹1200"
)

print(
    "Month 3 : ₹1800"
)

print(
    "Month 4 : ₹2600"
)

print(
    "Month 5 : ₹3500"
)

print()

print(
    "Predicted collection for Month 6: ₹",
    round(prediction[0], 2)
)

print()

print(
    "AI model: Linear Regression"
)

print(
    "=============================================="
)