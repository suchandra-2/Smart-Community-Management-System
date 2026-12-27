
import numpy as np
from sklearn.linear_model import LinearRegression


# Historical monthly collection data
months = np.array([[1], [2], [3], [4], [5]])

collected_amount = np.array([
    500,
    1200,
    1800,
    2600,
    3500
])


# Train Linear Regression model
model = LinearRegression()
model.fit(months, collected_amount)


def predict_next_month():
    """Predict collection for the next month."""

    next_month = np.array([[6]])
    prediction = model.predict(next_month)

    return round(float(prediction[0]), 2)


if __name__ == "__main__":
    print("SMART COMMITTEE COLLECTION PREDICTION")
    print("--------------------------------------")

    for month, amount in zip(
        months.flatten(),
        collected_amount
    ):
        print(f"Month {month}: ₹{amount}")

    print(
        f"\nPredicted collection for Month 6: "
        f"₹{predict_next_month():,.2f}"
    )

    print("AI Model: Linear Regression")
