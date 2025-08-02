import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

def train_model(df):
    df = df.copy()

    df["Close"] = pd.to_numeric(df["Close"], errors="coerce")
    df["Volume"] = pd.to_numeric(df["Volume"], errors="coerce")
    df["RSI"] = pd.to_numeric(df.get("RSI", pd.Series([None]*len(df))), errors="coerce")
    df["MACD"] = df["Close"].ewm(span=12).mean() - df["Close"].ewm(span=26).mean()
    df["Target"] = (df["Close"].shift(-1) > df["Close"]).astype(int)

    df.dropna(subset=["RSI", "MACD", "Volume", "Target"], inplace=True)

    X = df[["RSI", "MACD", "Volume"]]
    y = df["Target"]

    if isinstance(y, pd.DataFrame):
        y = y.iloc[:, 0]
    y = y.squeeze()
    y = pd.Series(y)

    
    print("X shape:", X.shape, "| y shape:", y.shape)
    print("y type:", type(y), "| y sample:", y.head())

    if X.empty or y.empty or len(X) != len(y):
        print("Empty or mismatched X and y shapes")
        return 0.0

    try:
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        model = DecisionTreeClassifier()
        model.fit(X_train, y_train)
        acc = accuracy_score(y_test, model.predict(X_test))
        return round(acc, 2)
    except Exception as e:
        print(f"Model training error: {e}")
        return 0.0
