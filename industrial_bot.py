import yfinance as yf
import pandas as pd
import tweepy

TICKERS = {
    "Copper": "HG=F",
    "Brent Crude": "BZ=F",
    "Semiconductors": "SMH",
    "Lithium & EV": "LIT",
    "Ocean Freight": "BDRY",
    "Steel": "SLX"
}

def fetch_industrial_data():
    print("📡 Fetching global industrial metrics...\n")
    results = {}
    for name, ticker in TICKERS.items():
        try:
            data = yf.download(ticker, period="2mo", progress=False)
            if data.empty:
                continue
            close_data = data['Close'].squeeze()
            latest_close = float(close_data.iloc[-1])
            ma_30 = float(close_data.tail(30).mean())
            percent_diff = ((latest_close - ma_30) / ma_30) * 100
            results[name] = {
                "Latest Price": round(latest_close, 2),
                "Trend (%)": round(percent_diff, 2)
            }
        except Exception as e:
            print(f"❌ Error fetching {name}: {e}")
    return results

def generate_insight_post(data):
    print("✍️ Drafting X post...\n")
    post_text = "⚙️ The Global Industrial Pulse\n"
    post_text += "Tracking 30-Day Supply Chain Trends:\n\n"
    for name, metrics in data.items():
        trend = metrics['Trend (%)']
        if trend > 2.0:
            emoji = "🟢"
        elif trend < -2.0:
            emoji = "🔴"
        else:
            emoji = "⚪"
        post_text += f"{emoji} {name}: {trend:>+5.2f}%\n"
    post_text += "\n🤖 Automated Python Pipeline"
    return post_text

def post_to_x(tweet_text):
    print("🚀 Connecting to X API...")
    
    # PASTE YOUR 4 KEYS HERE - CAREFUL NOT TO ADD SPACES AT THE START OF THE LINE
    API_KEY = "dnPEp0CDVMR2d7Eu7uVF1U6O1"
    API_SECRET = "8BSHKihZpUAqQZ07PxoPlnkeUWBhJEhGpQEB02KUXcvt854zJj"
    ACCESS_TOKEN = "2059232899086577664-BCI5iEo77P5QPMQ7p3T3mxoqFLQens"
    ACCESS_TOKEN_SECRET = "WFl3KDCPIsXbALEvE69k6MezDgiayWaFJ3oUk3RdFNB1R"

    try:
        client = tweepy.Client(
            consumer_key=API_KEY,
            consumer_secret=API_SECRET,
            access_token=ACCESS_TOKEN,
            access_token_secret=ACCESS_TOKEN_SECRET
        )
        
        response = client.create_tweet(text=tweet_text)
        print(f"✅ BOOM! Tweet posted successfully. ID: {response.data['id']}")
        
    except Exception as e:
        print(f"❌ Failed to post tweet: {e}")

if __name__ == "__main__":
    industrial_data = fetch_industrial_data()
    final_tweet = generate_insight_post(industrial_data)
    
    print("====================================")
    print(final_tweet)
    print("====================================\n")
    
    # Notice this line has exactly 4 spaces before it, no more, no less!
    post_to_x(final_tweet)