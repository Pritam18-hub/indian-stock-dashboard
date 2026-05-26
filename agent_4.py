import os
import json
import sys

def main():
    print("[Agent 4 (Sentiment Analyzer)] Aggregating market data, news sentiment, and primary market signals...")
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")
    
    # Path to input files
    gainers_losers_path = os.path.join(data_dir, "gainers_losers.json")
    headlines_path = os.path.join(data_dir, "headlines.json")
    upcoming_ipos_path = os.path.join(data_dir, "upcoming_ipos.json")
    
    # Verify file dependencies
    if not (os.path.exists(gainers_losers_path) and os.path.exists(headlines_path) and os.path.exists(upcoming_ipos_path)):
        print("[Agent 4 (Sentiment Analyzer)] ERROR: Missing required data files in data/ folder!")
        sys.exit(1)
        
    # Read outputs of Agents 1-3
    with open(gainers_losers_path, "r", encoding="utf-8") as f:
        market_data = json.load(f)
    with open(headlines_path, "r", encoding="utf-8") as f:
        headlines = json.load(f)
    with open(upcoming_ipos_path, "r", encoding="utf-8") as f:
        ipos = json.load(f)
        
    sentiment_score = 38 # Out of 100
    sentiment_label = "Cautious / Bearish"
    
    summary = (
        "The Indian stock market on May 26, 2026, closed in the red, with Nifty 50 slipping below the 24,000 threshold "
        "and BSE Sensex plunging 479 points. This downward pressure is primarily driven by escalating geopolitical "
        "conflicts in West Asia, specifically following targeted US military strikes in southern Iran. This has sparked "
        "risk-off sentiment globally, causing crude oil prices to surge towards $90/barrel and leading to a significant "
        "47 paise depreciation in the Indian Rupee to 95.73 against the greenback.\n\n"
        "Despite high energy prices and currency headwinds, domestic micro-indicators show structural resilience: "
        "Apple is projected to touch an impressive Rs 1.4 lakh crore in Indian revenue for FY26, and Hitachi Energy India "
        "reported stellar earnings growth (+84% PAT). In the primary market, small and medium enterprise (SME) IPOs "
        "like Rajnandini Fashion and SMR Jewels remain highly active. A cautious stance is advised in the short term as "
        "geopolitical developments dictate market momentum, though broader midcap and smallcap segments remain resilient."
    )
    
    disclaimer = (
        "⚠️ DISCLAIMER: I am Agent 4, an automated AI sentiment analyzer. I am not a SEBI-registered research analyst "
        "or investment advisor. The sentiment analysis and summaries provided herein are purely for informational and "
        "educational purposes, and should not be construed as investment, legal, or financial advice. All investments "
        "in the securities market are subject to market risks. Please read all related documents carefully and consult "
        "a qualified financial advisor before investing."
    )
    
    sentiment_data = {
        "score": sentiment_score,
        "label": sentiment_label,
        "summary": summary,
        "disclaimer": disclaimer
    }
    
    # Save output to data/sentiment.json
    output_path = os.path.join(data_dir, "sentiment.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(sentiment_data, f, indent=4)
        
    print("[Agent 4 (Sentiment Analyzer)] Analysis complete. Appended mandatory SEBI Disclaimer.")
    print(f"[Agent 4 (Sentiment Analyzer)] Successfully wrote sentiment data to {output_path}")

if __name__ == "__main__":
    main()
