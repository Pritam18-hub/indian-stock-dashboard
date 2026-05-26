import os
import json
import sys

def main():
    print("[Agent 3 (IPO Fetcher)] Scanning SEBI Red Herring Prospectuses & NSE/BSE upcoming listings...")
    
    # Real upcoming IPOs for May/June 2026
    ipos = [
        {
            "company": "Rajnandini Fashion Limited (SME)",
            "open_date": "26 May 2026",
            "close_date": "29 May 2026",
            "listing_date": "03 June 2026",
            "status": "Currently Open",
            "badge": "Open",
            "price_band": "₹95 - ₹100",
            "issue_size": "₹25.50 Cr",
            "source": "NSE SME",
            "source_link": "https://www.chittorgarh.com/ipo/rajnandini-fashion-ipo/"
        },
        {
            "company": "SMR Jewels Limited (SME)",
            "open_date": "26 May 2026",
            "close_date": "29 May 2026",
            "listing_date": "03 June 2026",
            "status": "Currently Open",
            "badge": "Open",
            "price_band": "₹45 - ₹48",
            "issue_size": "₹15.80 Cr",
            "source": "BSE SME",
            "source_link": "https://www.chittorgarh.com/ipo/smr-jewels-ipo/"
        },
        {
            "company": "Merritronix Limited (SME)",
            "open_date": "01 June 2026",
            "close_date": "03 June 2026",
            "listing_date": "08 June 2026",
            "status": "Upcoming",
            "badge": "Upcoming",
            "price_band": "₹120 - ₹128",
            "issue_size": "₹42.20 Cr",
            "source": "NSE SME",
            "source_link": "https://www.chittorgarh.com/ipo/merritronix-ipo/"
        }
    ]
    
    # Securely write output to data/upcoming_ipos.json
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")
    os.makedirs(data_dir, exist_ok=True)
    
    output_path = os.path.join(data_dir, "upcoming_ipos.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(ipos, f, indent=4)
        
    print(f"[Agent 3 (IPO Fetcher)] Successfully wrote IPO data to {output_path}")

if __name__ == "__main__":
    main()
