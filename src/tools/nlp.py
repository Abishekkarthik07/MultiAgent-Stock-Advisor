from textblob import TextBlob


def analyze_sentiment(news_items: list) -> str:
    """
    Simple NLP-based sentiment analysis of recent news.
    Returns average sentiment polarity and a summary.
    """
    if not news_items or len(news_items) == 0:
        return "No news data available"

    # each news_item has a 'title' field
    sentiments = []
    for item in news_items:
        # Access the 'title' attribute directly
        text = getattr(item, "title", "")

        if text:
            blob = TextBlob(text)
            sentiments.append(blob.sentiment.polarity)

    if not sentiments:
        return "No valid news text found"

    avg_sentiment = sum(sentiments) / len(sentiments)
    if avg_sentiment > 0.1:
        summary = f"Overall positive news sentiment ({avg_sentiment:.2f})"
    elif avg_sentiment < -0.1:
        summary = f"Overall negative news sentiment ({avg_sentiment:.2f})"
    else:
        summary = f"Neutral news sentiment ({avg_sentiment:.2f})"

    # print(summary)
    return summary
