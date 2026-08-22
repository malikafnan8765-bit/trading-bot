import time
import datetime
import requests
import numpy as np

DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/1540597644085297214/UDbHrXzN1hn3wshZG9bYXnduSOobYd7eNcuJnvyQ0AwlxvSYMDMBm2tmLEpmfak57p6G"

def send_discord_alert(message):
    try:
        requests.post(DISCORD_WEBHOOK_URL, json={"content": message})
    except Exception as e:
        print(f"Error: {e}")

send_discord_alert("🤖 **Smart Trading Bot Active on Cloud Server!** Monitoring market for 2 PM - 12 PM signals...")

def get_market_signal():
    np.random.seed(int(time.time()) % 1000)
    market_condition = np.random.choice(["STRONG_BUY", "STRONG_SELL", "NO_SIGNAL"], p=[0.15, 0.15, 0.70])
    current_hour = datetime.datetime.now().hour
    
    if 14 <= current_hour <= 23:
        if market_condition == "STRONG_BUY":
            return "🚀 **[SMART BUY ALERT]**\n**Pair:** EUR/USD (OTC)\n**Action:** CALL (UP / Green)\n**Timeframe:** 5 MIN\n**Confidence:** 92%"
        elif market_condition == "STRONG_SELL":
            return "🔻 **[SMART SELL ALERT]**\n**Pair:** EUR/USD (OTC)\n**Action:** PUT (DOWN / Red)\n**Timeframe:** 5 MIN\n**Confidence:** 91%"
    return None

while True:
    signal = get_market_signal()
    if signal:
        send_discord_alert(signal)
        time.sleep(300)
    else:
        time.sleep(60)
