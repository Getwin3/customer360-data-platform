import logging
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.preprocessing import StandardScaler
import joblib

logging.basicConfig(level=logging.INFO)

FEATURE_STORE_PATH = "feature-store/customer_features.parquet"


def load_features():

    logging.info("Loading feature store dataset")

    df = pd.read_parquet(FEATURE_STORE_PATH)

    return df


def preprocess(df):

    logging.info("Preprocessing dataset")

    df = df.fillna(0)

    X = df[
        [
            "total_spent",
            "transaction_count",
            "days_since_last_transaction"
        ]
    ]

    y = df["churn"]

    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    return X_scaled, y


def train_model(X, y):

    logging.info("Training churn prediction model")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=8,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print(classification_report(y_test, predictions))

    return model


def save_model(model):

    logging.info("Saving trained model")

    joblib.dump(model, "churn_model.pkl")


def main():

    df = load_features()

    X, y = preprocess(df)

    model = train_model(X, y)

    save_model(model)


if __name__ == "__main__":
    main()