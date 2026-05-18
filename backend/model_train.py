import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from utils.preprocess import clean_text

# Dataset

data = {
    "Review": [

        # ================= POSITIVE (40) =================
        "Amazing product quality and performance",
        "Excellent service experience overall",
        "Very happy with this application",
        "Loved the user interface and design",
        "Great experience, works smoothly",
        "Super fast and highly responsive system",
        "Highly recommended for everyone",
        "Best app I have ever used",
        "Fantastic performance and speed",
        "Very useful and helpful tool",
        "Good quality product and service",
        "Impressive features and design",
        "Works perfectly fine without issues",
        "I love this platform so much",
        "Very satisfied with the service",
        "Nice and clean user interface",
        "Awesome experience using this app",
        "Top notch customer support",
        "Very reliable and stable system",
        "Great customer support experience",
        "Easy to use and understand",
        "Excellent UI and smooth navigation",
        "Very responsive and quick system",
        "Loved it a lot, very useful",
        "Perfect solution for my needs",
        "Outstanding performance overall",
        "Brilliant work by the developers",
        "Very smooth and fast experience",
        "Impressive accuracy and results",
        "Highly useful and efficient tool",
        "Great value for money product",
        "Exceptional service quality",
        "Very user friendly application",
        "Everything works perfectly well",
        "Excellent functionality and features",
        "Very good experience overall",
        "Extremely satisfied with this app",
        "Works better than expected",
        "I am very impressed with it",
        "Fantastic user experience",

        # ================= NEGATIVE (40) =================
        "Worst experience I have ever had",
        "Very bad product quality and service",
        "Totally disappointed with this app",
        "Not working properly at all",
        "Very slow performance and lagging",
        "I hated using this application",
        "Poor service and very unhelpful support",
        "Too many bugs and errors",
        "Completely useless and broken system",
        "Very frustrating experience overall",
        "Bad user interface and design",
        "Crashes frequently and stops working",
        "Not satisfied at all with service",
        "Worst app I have ever used",
        "Very confusing and messy design",
        "Lagging too much and slow response",
        "Poor functionality and performance",
        "Not recommended at all",
        "Waste of time and effort",
        "Very low quality product",
        "Customer support is extremely bad",
        "Very annoying experience",
        "Does not work properly at all",
        "Full of errors and bugs",
        "Very poor performance overall",
        "Disappointed with the service",
        "Bad experience overall",
        "Not useful at all",
        "Extremely slow and unresponsive",
        "Very unstable application",
        "Keeps freezing again and again",
        "Not reliable system at all",
        "Very poor design and layout",
        "Worst interface ever used",
        "Completely broken system",
        "Very bad experience using this app",
        "Nothing works properly here",
        "Highly disappointing product",
        "I regret using this application",
        "Support team is useless and slow",

        # ================= NEUTRAL (40) =================
        "It is okay, nothing special",
        "Average experience overall",
        "Neither good nor bad experience",
        "Normal product with basic features",
        "Nothing special in this application",
        "Just fine and usable",
        "It works as expected",
        "Okay service, not too great",
        "Moderate performance overall",
        "Decent app with average features",
        "Not bad and not great",
        "Average quality product",
        "It is acceptable for use",
        "Nothing impressive about it",
        "Fair enough for basic use",
        "Satisfactory experience overall",
        "Neutral feelings about this product",
        "It is fine to use daily",
        "Works normally without issues",
        "So-so experience using this app",
        "No major issues found",
        "Balanced performance overall",
        "Not too good not too bad",
        "Standard application with normal features",
        "It is usable but average",
        "Nothing extraordinary here",
        "Mediocre performance overall",
        "Neutral review of the product",
        "It does the job properly",
        "Okayish system overall",
        "Neither impressive nor bad",
        "Moderate experience using it",
        "Basic functionality available",
        "Average user experience",
        "Nothing much to say about it",
        "It is alright for basic tasks",
        "Works fine but nothing special",
        "Neither useful nor harmful",
        "Just an average tool",
        "Acceptable but not impressive"
    ],


    'Sentiment': [

        # Positive (35)
        "Positive","Positive","Positive","Positive","Positive",
        "Positive","Positive","Positive","Positive","Positive",
        "Positive","Positive","Positive","Positive","Positive",
        "Positive","Positive","Positive","Positive","Positive",
        "Positive","Positive","Positive","Positive","Positive",
        "Positive","Positive","Positive","Positive","Positive",
        "Positive","Positive","Positive","Positive","Positive",
        "Positive","Positive","Positive","Positive","Positive",


        # Negative (35)
        "Negative","Negative","Negative","Negative","Negative",
        "Negative","Negative","Negative","Negative","Negative",
        "Negative","Negative","Negative","Negative","Negative",
        "Negative","Negative","Negative","Negative","Negative",
        "Negative","Negative","Negative","Negative","Negative",
        "Negative","Negative","Negative","Negative","Negative",
        "Negative","Negative","Negative","Negative","Negative",
        "Negative","Negative","Negative","Negative","Negative",


        # Neutral (35)
        "Neutral","Neutral","Neutral","Neutral","Neutral",
        "Neutral","Neutral","Neutral","Neutral","Neutral",
        "Neutral","Neutral","Neutral","Neutral","Neutral",
        "Neutral","Neutral","Neutral","Neutral","Neutral",
        "Neutral","Neutral","Neutral","Neutral","Neutral",
        "Neutral","Neutral","Neutral","Neutral","Neutral",
        "Neutral","Neutral","Neutral","Neutral","Neutral",
        "Neutral","Neutral","Neutral","Neutral","Neutral",
    ]
}

df = pd.DataFrame(data)
df['Review'] = df['Review'].fillna('')


df['Cleaned'] = df['Review'].apply(clean_text)

# Vectorization
vectorizer = TfidfVectorizer(ngram_range=(1,2))

X = vectorizer.fit_transform(df['Cleaned'])

y = df['Sentiment']

# Model
model = MultinomialNB()

model.fit(X, y)

# Save model
joblib.dump(
    model,
    'saved_model/sentiment_model.pkl'
)

joblib.dump(
    vectorizer,
    'vectorizer/tfidf_vectorizer.pkl'
)

print("Model Trained Successfully")