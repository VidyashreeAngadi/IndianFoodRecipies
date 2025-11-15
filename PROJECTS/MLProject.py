import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import seaborn as sns
import matplotlib.pyplot as plt

# Simulated Dataset
data = {
    'heart_rate': [70, 85, 60, 120, 130, 75, 55, 95, 100, 65],
    'sleep_hours': [8, 5, 7, 4, 3, 7.5, 9, 5.5, 6, 8],
    'work_hours': [6, 10, 7, 12, 13, 8, 5, 11, 9, 6],
    'stress_level': ['Low', 'High', 'Low', 'High', 'High', 'Medium', 'Low', 'High', 'Medium', 'Low']
}

df = pd.DataFrame(data)

# Encoding Target
df['stress_level_encoded'] = df['stress_level'].map({'Low': 0, 'Medium': 1, 'High': 2})

# Features and Labels
X = df[['heart_rate', 'sleep_hours', 'work_hours']]
y = df['stress_level_encoded']

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Evaluation
print("Classification Report:\n")
print(classification_report(y_test, y_pred, target_names=['Low', 'Medium', 'High']))

# 🎵 Music Recommendation Based on Predicted Stress
def recommend_music(stress_level):
    if stress_level == 0:
        return "Upbeat Pop or Dance Music"
    elif stress_level == 1:
        return "Chill Lofi or Acoustic Tracks"
    else:
        return "Calming Classical or Nature Sounds"

# Predict on New Data
new_user = np.array([[110, 4.5, 11]])  # Example input: High heart rate, low sleep, long work
predicted_stress = model.predict(new_user)[0]
stress_labels = {0: 'Low', 1: 'Medium', 2: 'High'}

print("\n🔍 Predicted Stress Level:", stress_labels[predicted_stress])
print("🎵 Recommended Music:", recommend_music(predicted_stress))

# Optional: Visualization
sns.pairplot(df, hue='stress_level')
plt.suptitle("Stress Factors Visualization", y=1.02)
plt.show()
