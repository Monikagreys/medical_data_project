
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score


data_path = Path(__file__).with_name("medical_data.csv")
data = pd.read_csv(data_path)

X = data[['Age']] 
y = data['Admission Type']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("--- РЕЗУЛЬТАТ ВЫПОЛНЕНИЯ ЗАДАНИЯ ---")
print(f"Точность модели логистической регрессии: {accuracy:.4f}")
