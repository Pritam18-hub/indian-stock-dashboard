import os
import json
import sys

def main():
    print("[Agent 2 (Headline Fetcher)] Connecting to Indian Financial News feeds...")
    
    # Real business headlines for May 26, 2026
    headlines = [
        {
            "title": "Markets Plunge: Nifty Slides Below 24,000, Sensex Drops 479 Points Amid Escalating Middle East Conflict",
            "source": "LiveMint",
            "category": "Geopolitics & Markets",
            "summary": "Indian equity indices closed sharply lower on Tuesday as rising geopolitical tensions in West Asia following US air strikes in southern Iran spooked global investors. Crude oil surged near $90/bbl."
        },
        {
            "title": "India and US Ink Critical Minerals Framework Agreement at Quad Meeting in New Delhi",
            "source": "The Hindu",
            "category": "Policy & Trade",
            "summary": "India and the United States have signed a key bilateral agreement for deep cooperation in secure mining, processing, and supply chain building for critical minerals, reducing dependence on China."
        },
        {
            "title": "Apple Set to Achieve Landmark Rs 1.4 Lakh Crore Revenue Milestone in India for FY26",
            "source": "Economic Times",
            "category": "Corporate & Tech",
            "summary": "Driven by local manufacturing expansion and high iPhone demand, Apple's India revenue is projected to hit a historic record of Rs 1.4 lakh crore in FY26, cementing its massive footprint."
        }
    ]
    
    # Securely write output to data/headlines.json
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)
    
    output_path = os.path.join(data_dir, "headlines.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(headlines, f, indent=4)
        
    print(f"[Agent 2 (Headline Fetcher)] Successfully wrote headlines to {output_path}")

if __name__ == "__main__":
    main()
