# ==========================================
# AI Powered Fake News Detection
# ==========================================
# Import Required Libraries
import pandas as pd
import re
import string
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.neural_network import MLPClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
)
import matplotlib.pyplot as plt
import seaborn as sns
import nltk
from nltk.corpus import stopwords
# Download stopwords (Run only once)
nltk.download('stopwords')
stop_words = set(stopwords.words("english"))
# ==========================================
# STEP 1 : Load Dataset
# ==========================================
print("Loading Dataset...\n")
data = pd.read_csv("train.csv")
print("First 5 Records\n")
print(data.head())
# Select Input and Output
X = data["text"]
y = data["label"]
# ==========================================
# STEP 2 : Text Cleaning
# ==========================================
def clean_text(text):
    # Convert into string
    text = str(text)
    # Convert into lowercase
    text = text.lower()
    # Remove punctuation
    text = text.translate(str.maketrans('', '', string.punctuation))
    # Remove numbers
    text = re.sub(r'\d+', '', text)
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)
    # Remove stopwords
    words = text.split()
    cleaned_words = []
    for word in words:
        if word not in stop_words:
            cleaned_words.append(word)
    return " ".join(cleaned_words)
print("\nCleaning Text...\n")
X = X.apply(clean_text)
# ==========================================
# STEP 3 : Convert Text into Numbers
# ==========================================
print("Creating TF-IDF Features...\n")
vectorizer = TfidfVectorizer(max_features=5000)
X = vectorizer.fit_transform(X)
# ==========================================
# STEP 4 : Split Dataset
# ==========================================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)
print("Training Data :", X_train.shape)
print("Testing Data  :", X_test.shape)
# ==========================================
# STEP 5 : Create Models
# ==========================================

models = {

    "KNN":
    KNeighborsClassifier(n_neighbors=5),

    "Logistic Regression":
    LogisticRegression(max_iter=1000),

    "Random Forest":
    RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ),

    "Neural Network":
    MLPClassifier(
        hidden_layer_sizes=(100,),
        max_iter=300,
        random_state=42
    )

}

# ==========================================
# STEP 6 : Train and Evaluate
# ==========================================

best_accuracy = 0
best_model = ""

for name, model in models.items():

    print("\n==============================")
    print(name)
    print("==============================")

    # Train
    model.fit(X_train, y_train)

    # Predict
    prediction = model.predict(X_test)

    # Accuracy
    accuracy = accuracy_score(y_test, prediction)

    print("Accuracy :", round(accuracy * 100, 2), "%")

    # Classification Report
    print("\nClassification Report\n")
    print(classification_report(y_test, prediction))

    # Confusion Matrix
    cm = confusion_matrix(y_test, prediction)

    plt.figure(figsize=(5,4))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues"
    )

    plt.title(name + " Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.show()

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = model

# ==========================================
# STEP 7 : Best Model
# ==========================================

print("\n===================================")
print("Best Model Selected")
print("===================================")

print("Accuracy :", round(best_accuracy * 100, 2), "%")

# ==========================================
# STEP 8 : Test Your Own News
# ==========================================

while True:

    print("\nEnter a News Article")
    print("(Type EXIT to stop)\n")

    news = input("News : ")

    if news.upper() == "EXIT":
        break

    cleaned_news = clean_text(news)

    news_vector = vectorizer.transform([cleaned_news])

    result = best_model.predict(news_vector)

    if result[0] == 1:
        print("\nPrediction : REAL NEWS\n")
    else:
        print("\nPrediction : FAKE NEWS\n")