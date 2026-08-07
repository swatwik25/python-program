import pandas as pd
import re
import string

from nltk.corpus import stopwords
import nltk

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.neural_network import MLPClassifier

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

import matplotlib.pyplot as plt
import seaborn as sns
nltk.download("stopwords")

stop_words = set(stopwords.words("english"))

df = pd.read_csv("train.csv")

print(df.head())
print(df.shape)
def clean_text(text):

    text = str(text).lower()

    text = re.sub(r'\d+', '', text)

    text = text.translate(str.maketrans('', '', string.punctuation))

    words = text.split()

    words = [word for word in words if word not in stop_words]

    return " ".join(words)
df["text"] = df["text"].apply(clean_text)
tfidf = TfidfVectorizer(max_features=5000)

X = tfidf.fit_transform(df["text"])

y = df["label"]
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
models = {
    "KNN": KNeighborsClassifier(),
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Random Forest": RandomForestClassifier(random_state=42),
    "Neural Network": MLPClassifier(max_iter=300, random_state=42)
}
best_model = None
best_accuracy = 0

for name, model in models.items():

    print("\n", "="*40)
    print(name)

    model.fit(X_train, y_train)

    prediction = model.predict(X_test)

    acc = accuracy_score(y_test, prediction)

    print("Accuracy :", round(acc*100,2), "%")
    print(classification_report(y_test, prediction))

    cm = confusion_matrix(y_test, prediction)

    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
    plt.title(name)
    plt.show()

    if acc > best_accuracy:
        best_accuracy = acc
        best_model = model


while True:

    news = input("\nEnter News (type exit to stop): ")

    if news.lower() == "exit":
        break

    news = clean_text(news)

    news = tfidf.transform([news])

    result = best_model.predict(news)

    if result[0] == 1:
        print("Real News")
    else:
        print("Fake News")