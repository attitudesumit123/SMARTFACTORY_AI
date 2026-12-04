import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


def train_model():
    np.random.seed(42)

    samples = 2000

    temperature = np.random.uniform(30, 100, samples)
    vibration = np.random.uniform(1, 12, samples)
    pressure = np.random.uniform(2, 9, samples)
    power = np.random.uniform(30, 100, samples)

    failure = (
        (temperature > 80) |
        (vibration > 8) |
        (pressure < 3)
    ).astype(int)

    X = np.column_stack((
        temperature,
        vibration,
        pressure,
        power
    ))

    y = failure

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    return model, accuracy
