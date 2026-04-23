import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
import joblib

df = pd.read_csv("cicd_dataset.csv")

# encode categorical
le_branch = LabelEncoder()
le_env = LabelEncoder()

df["branch"] = le_branch.fit_transform(df["branch"])
df["environment"] = le_env.fit_transform(df["environment"])

X = df.drop("status", axis=1)
y = df["status"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, pred))

# save model
joblib.dump(model, "model.pkl")
