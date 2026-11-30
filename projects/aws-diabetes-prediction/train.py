import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from pathlib import Path

# Load the course dataset and separate outcome from predictors.
df = pd.read_csv('datasets/diabetes.csv')
X = df.drop('Outcome', axis=1)
y = df['Outcome']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
model.fit(X_train, y_train)
pred = model.predict(X_test)
print('Accuracy:', accuracy_score(y_test, pred))
print(classification_report(y_test, pred))
print(pd.Series(model.feature_importances_, index=X.columns).sort_values(ascending=False))

Path('models').mkdir(exist_ok=True)
with open('models/diabetes_model.pkl', 'wb') as f:
    pickle.dump(model, f)
