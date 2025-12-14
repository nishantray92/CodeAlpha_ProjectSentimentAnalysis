from textblob import TextBlob

texts = [
    "This product is amazing and works perfectly!",
    "Worst purchase ever. Completely disappointed.",
    "The delivery was okay, nothing special.",
    "I love the new features of this mobile phone.",
    "The company reported a decline in profits this year."
]

print("----- SENTIMENT ANALYSIS REPORT -----\n")

for text in texts:
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"
        emotion = "Happiness / Satisfaction"
    elif polarity < 0:
        sentiment = "Negative"
        emotion = "Anger / Disappointment"
    else:
        sentiment = "Neutral"
        emotion = "Neutral / Informative"

    print("Text:", text)
    print("Polarity Score:", polarity)
    print("Sentiment:", sentiment)
    print("Detected Emotion:", emotion)
    print("-----------------------------------")
