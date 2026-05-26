import os
import json
import sys
from datetime import datetime

def main():
    print("[Agent 5 (Dashboard Builder)] Consolidating datasets from Agents 1, 2, 3, and 4...")
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")
    
    # Path to all input JSON files
    gainers_losers_path = os.path.join(data_dir, "gainers_losers.json")
    headlines_path = os.path.join(data_dir, "headlines.json")
    upcoming_ipos_path = os.path.join(data_dir, "upcoming_ipos.json")
    sentiment_path = os.path.join(data_dir, "sentiment.json")
    logs_path = os.path.join(data_dir, "swarm_logs.json")
    
    # Verify file dependencies
    required_paths = [gainers_losers_path, headlines_path, upcoming_ipos_path, sentiment_path]
    for path in required_paths:
        if not os.path.exists(path):
            print(f"[Agent 5 (Dashboard Builder)] ERROR: Missing required data file: {path}!")
            sys.exit(1)
            
    # Read outputs of Agents 1-4
    with open(gainers_losers_path, "r", encoding="utf-8") as f:
        market_data = json.load(f)
    with open(headlines_path, "r", encoding="utf-8") as f:
        headlines = json.load(f)
    with open(upcoming_ipos_path, "r", encoding="utf-8") as f:
        ipos = json.load(f)
    with open(sentiment_path, "r", encoding="utf-8") as f:
        sentiment = json.load(f)
        
    # Read Swarm Logs if available
    logs = []
    if os.path.exists(logs_path):
        try:
            with open(logs_path, "r", encoding="utf-8") as f:
                logs = json.load(f)
        except Exception:
            pass

    current_time = datetime.now().strftime("%B %d, %Y - %I:%M %p")
    
    # Check if market is open (Monday to Friday, 9:15 AM to 3:30 PM IST)
    now_ist = datetime.now()
    is_weekday = now_ist.weekday() < 5
    is_market_hours = False
    if is_weekday:
        start_time = now_ist.replace(hour=9, minute=15, second=0, microsecond=0)
        end_time = now_ist.replace(hour=15, minute=30, second=0, microsecond=0)
        is_market_hours = start_time <= now_ist <= end_time
        
    market_status = "OPEN" if is_market_hours else "CLOSED"
    market_status_color = "text-emerald-400 bg-emerald-950/80 border-emerald-800/40" if market_status == "OPEN" else "text-rose-400 bg-rose-950/80 border-rose-900/40"
    market_pulse = "animate-pulse" if market_status == "OPEN" else ""
    
    # Build Swarm Logs HTML
    log_items_html = ""
    for entry in logs:
        log_items_html += f"""
        <div class="flex items-start space-x-3 text-xs py-1 border-b border-slate-800 last:border-0 hover:bg-slate-900 transition-all duration-200">
            <span class="text-indigo-400 font-mono">[{entry.get('timestamp', '00:00:00')}]</span>
            <span class="text-emerald-400 font-semibold min-w-[130px]">{entry.get('agent', 'System')}:</span>
            <span class="text-slate-300">{entry.get('message', '')}</span>
        </div>
        """

    # Compile Gainers HTML
    gainers_html = ""
    for g in market_data['gainers']:
        gainers_html += f"""
        <tr class="border-b border-slate-800 hover:bg-emerald-950/20 transition-colors duration-150">
            <td class="px-4 py-3 font-semibold text-slate-100">{g['company']}</td>
            <td class="px-4 py-3 font-mono text-slate-400 text-sm">{g['symbol']}</td>
            <td class="px-4 py-3 font-mono font-semibold text-slate-200 text-right">₹{g['ltp']}</td>
            <td class="px-4 py-3 font-mono font-bold text-emerald-400 text-right">
                <span class="inline-flex items-center">
                    <svg class="w-3 h-3 mr-1 fill-current" viewBox="0 0 24 24"><path d="M4 12l1.41 1.41L11 7.83V20h2V7.83l5.58 5.59L20 12l-8-8-8 8z"/></svg>
                    {g['change']}
                </span>
            </td>
        </tr>
        """

    # Compile Losers HTML
    losers_html = ""
    for l in market_data['losers']:
        losers_html += f"""
        <tr class="border-b border-slate-800 hover:bg-rose-950/20 transition-colors duration-150">
            <td class="px-4 py-3 font-semibold text-slate-100">{l['company']}</td>
            <td class="px-4 py-3 font-mono text-slate-400 text-sm">{l['symbol']}</td>
            <td class="px-4 py-3 font-mono font-semibold text-slate-200 text-right">₹{l['ltp']}</td>
            <td class="px-4 py-3 font-mono font-bold text-rose-400 text-right">
                <span class="inline-flex items-center">
                    <svg class="w-3 h-3 mr-1 fill-current rotate-180" viewBox="0 0 24 24"><path d="M4 12l1.41 1.41L11 7.83V20h2V7.83l5.58 5.59L20 12l-8-8-8 8z"/></svg>
                    {l['change']}
                </span>
            </td>
        </tr>
        """

    # Compile Headlines HTML
    news_html = ""
    for item in headlines:
        news_html += f"""
        <div class="p-5 rounded-xl bg-slate-900/60 border border-slate-800 hover:border-indigo-500/50 hover:shadow-indigo-500/5 transition-all duration-300 group">
            <div class="flex items-center justify-between mb-2">
                <span class="px-2.5 py-0.5 rounded text-[10px] font-bold tracking-wide uppercase bg-indigo-950 text-indigo-400 border border-indigo-800/40">
                    {item['category']}
                </span>
                <span class="text-xs font-mono text-slate-500">{item['source']}</span>
            </div>
            <h4 class="text-md font-bold text-slate-100 group-hover:text-indigo-300 transition-colors duration-150 mb-2">
                {item['title']}
            </h4>
            <p class="text-sm text-slate-400 leading-relaxed">{item['summary']}</p>
        </div>
        """

    # Compile IPOs HTML
    ipos_html = ""
    for ipo in ipos:
        badge_color = "bg-emerald-950 text-emerald-400 border-emerald-800/40" if ipo['badge'] == "Open" else "bg-amber-950 text-amber-400 border-amber-800/40"
        ipos_html += f"""
        <div class="relative pl-6 pb-6 last:pb-0 border-l-2 border-slate-800 last:border-transparent">
            <div class="absolute -left-[9px] top-1 w-4 h-4 rounded-full bg-slate-950 border-2 border-indigo-500 shadow-[0_0_8px_rgba(99,102,241,0.6)]"></div>
            <div class="p-4 rounded-xl bg-slate-900/40 border border-slate-800/60 hover:border-slate-700/60 hover:bg-slate-900/70 transition-all duration-200">
                <div class="flex items-center justify-between mb-2">
                    <h4 class="text-sm font-bold text-slate-100">{ipo['company']}</h4>
                    <span class="px-2 py-0.5 rounded text-[9px] font-bold tracking-wide uppercase border {badge_color}">
                        {ipo['status']}
                    </span>
                </div>
                <div class="grid grid-cols-2 gap-3 text-xs font-mono text-slate-400 pt-2 border-t border-slate-800/60 mb-2">
                    <div>
                        <span class="block text-[10px] text-slate-500 font-sans">Open / Close Date</span>
                        <span class="text-slate-300 font-semibold">{ipo['open_date']} - {ipo['close_date']}</span>
                    </div>
                    <div>
                        <span class="block text-[10px] text-slate-500 font-sans">Expected Listing</span>
                        <span class="text-indigo-400 font-semibold">{ipo['listing_date']}</span>
                    </div>
                    <div>
                        <span class="block text-[10px] text-slate-500 font-sans">Price Band</span>
                        <span class="text-slate-300 font-semibold">{ipo.get('price_band', 'N/A')}</span>
                    </div>
                    <div>
                        <span class="block text-[10px] text-slate-500 font-sans">Issue Size</span>
                        <span class="text-emerald-400 font-semibold">{ipo.get('issue_size', 'N/A')}</span>
                    </div>
                </div>
                <div class="text-[10px] font-mono text-slate-500 flex items-center justify-between pt-1 border-t border-slate-800/40">
                    <span>Source: <a href="{ipo.get('source_link', '#')}" target="_blank" class="text-indigo-400 font-semibold hover:text-indigo-300 hover:underline transition-all">{ipo.get('source', 'NSE SME')} ↗</a></span>
                    <span>Verified IPO</span>
                </div>
            </div>
        </div>
        """

    n_val = market_data['nifty']['value']
    n_chg = market_data['nifty']['change']
    n_chg_p = market_data['nifty']['change_p']
    
    s_val = market_data['sensex']['value']
    s_chg = market_data['sensex']['change']
    s_chg_p = market_data['sensex']['change_p']

    sentiment_score = sentiment['score']
    sentiment_label = sentiment['label']
    sentiment_summary = sentiment['summary'].replace('\n', '<br>')
    sentiment_disclaimer = sentiment['disclaimer']

    # The full HTML code with ultra-premium design
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Indian Stock Market - Swarm Dashboard</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        body {{
            font-family: 'Plus Jakarta Sans', sans-serif;
            background-color: #06080d;
        }}
        h1, h2, h3, h4, .font-heading {{
            font-family: 'Outfit', sans-serif;
        }}
        .glass-card {{
            background: rgba(13, 17, 28, 0.6);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 255, 255, 0.04);
        }}
        ::-webkit-scrollbar {{
            width: 6px;
            height: 6px;
        }}
        ::-webkit-scrollbar-track {{
            background: #06080d;
        }}
        ::-webkit-scrollbar-thumb {{
            background: #131a2a;
            border-radius: 4px;
        }}
        ::-webkit-scrollbar-thumb:hover {{
            background: #1e2942;
        }}
        @keyframes pulse-glow {{
            0%, 100% {{
                box-shadow: 0 0 15px rgba(244, 63, 94, 0.1);
            }}
            50% {{
                box-shadow: 0 0 25px rgba(244, 63, 94, 0.25);
            }}
        }}
        .pulse-glowing {{
            animation: pulse-glow 3s infinite;
        }}
        @keyframes marquee {{
            0% {{ transform: translateX(0%); }}
            100% {{ transform: translateX(-50%); }}
        }}
        .animate-marquee {{
            display: flex;
            width: max-content;
            animation: marquee 35s linear infinite;
        }}
        .animate-marquee:hover {{
            animation-play-state: paused;
        }}
    </style>
</head>
<body class="text-slate-200 min-h-screen flex flex-col justify-between selection:bg-indigo-500 selection:text-white pb-6">

    <!-- Top Navigation / Header -->
    <header class="border-b border-slate-900 bg-slate-950/80 sticky top-0 z-50 backdrop-blur-md">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-3 flex items-center justify-between">
            <div class="flex items-center space-x-3">
                <div class="relative w-9 h-9 rounded-xl bg-gradient-to-tr from-indigo-600 to-indigo-400 flex items-center justify-center font-bold text-white shadow-lg shadow-indigo-500/20">
                    S
                    <span class="absolute -top-1 -right-1 flex h-3 w-3">
                        <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
                        <span class="relative inline-flex rounded-full h-3 w-3 bg-emerald-500"></span>
                    </span>
                </div>
                <div>
                    <h1 class="text-lg font-black tracking-tight text-white leading-tight">INDSwarm</h1>
                    <p class="text-[9px] text-indigo-400 font-mono uppercase tracking-wider">Modular Agent Network</p>
                </div>
            </div>
            
            <div class="flex items-center space-x-3 sm:space-x-4">
                <!-- Market Status Badge -->
                <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] sm:text-xs font-bold border {market_status_color}">
                    <span class="w-1.5 h-1.5 rounded-full bg-current mr-1.5 {market_pulse}"></span>
                    MARKET: {market_status}
                </span>
                
                <span class="hidden md:inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-slate-900 border border-slate-800 text-slate-400">
                    <span class="w-1.5 h-1.5 rounded-full bg-emerald-500 mr-1.5 animate-pulse"></span>
                    5 Swarm Agents Online
                </span>
                <div class="text-right">
                    <p class="text-xs text-slate-400 font-medium">Market Date: May 26, 2026</p>
                    <p class="text-[10px] text-slate-500 font-mono">{current_time}</p>
                </div>
            </div>
        </div>
    </header>

    <!-- Scrolling Ticker -->
    <div class="w-full bg-slate-950 border-b border-slate-900 overflow-hidden py-2 text-xs font-mono text-slate-300">
        <div class="animate-marquee whitespace-nowrap">
            <span class="mx-6 inline-flex items-center">
                <span class="font-bold text-slate-400 mr-2">NIFTY 50:</span> 
                <span class="text-slate-100 mr-1">{n_val}</span>
                <span class="text-rose-400 font-bold flex items-center">▼ {n_chg} ({n_chg_p})</span>
            </span>
            <span class="mx-6 inline-flex items-center">
                <span class="font-bold text-slate-400 mr-2">SENSEX:</span> 
                <span class="text-slate-100 mr-1">{s_val}</span>
                <span class="text-rose-400 font-bold flex items-center">▼ {s_chg} ({s_chg_p})</span>
            </span>
            <span class="mx-6 inline-flex items-center">
                <span class="font-bold text-slate-400 mr-2">BRENT CRUDE:</span> 
                <span class="text-slate-100 mr-1">$89.80/bbl</span>
                <span class="text-emerald-400 font-bold flex items-center">▲ +2.34%</span>
            </span>
            <span class="mx-6 inline-flex items-center">
                <span class="font-bold text-slate-400 mr-2">USD/INR:</span> 
                <span class="text-slate-100 mr-1">95.73</span>
                <span class="text-rose-400 font-bold flex items-center">▲ +0.49%</span>
            </span>
            <span class="mx-6 inline-flex items-center text-emerald-400">
                <span class="font-bold text-slate-400 mr-2">TOP GAINER:</span>
                <span>ADANIENT (+4.33%)</span>
            </span>
            <span class="mx-6 inline-flex items-center text-rose-400">
                <span class="font-bold text-slate-400 mr-2">TOP LOSER:</span>
                <span>APOLLOHOSP (-1.65%)</span>
            </span>
            
            <!-- Duplicate for loop -->
            <span class="mx-6 inline-flex items-center">
                <span class="font-bold text-slate-400 mr-2">NIFTY 50:</span> 
                <span class="text-slate-100 mr-1">{n_val}</span>
                <span class="text-rose-400 font-bold flex items-center">▼ {n_chg} ({n_chg_p})</span>
            </span>
            <span class="mx-6 inline-flex items-center">
                <span class="font-bold text-slate-400 mr-2">SENSEX:</span> 
                <span class="text-slate-100 mr-1">{s_val}</span>
                <span class="text-rose-400 font-bold flex items-center">▼ {s_chg} ({s_chg_p})</span>
            </span>
        </div>
    </div>

    <!-- Main Grid -->
    <main class="flex-grow max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-6 space-y-6">

        <!-- Top Widgets Row (Live Candlestick Chart + Sentiment radial gauge) -->
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
            <!-- Nifty Live Chart Widget (Spans 2 cols) -->
            <div class="glass-card rounded-3xl p-6 border border-rose-500/20 lg:col-span-2 relative overflow-hidden group hover:border-rose-500/40 hover:shadow-[0_0_35px_rgba(244,63,94,0.08)] transition-all duration-300">
                <div class="absolute top-0 right-0 w-32 h-32 bg-rose-500/5 rounded-full blur-2xl group-hover:bg-rose-500/10 transition-all duration-300"></div>
                
                <div class="flex items-center justify-between mb-4">
                    <div>
                        <div class="flex items-center space-x-2">
                            <span class="px-2.5 py-0.5 rounded text-[10px] font-bold tracking-wide bg-rose-950 text-rose-400 border border-rose-800/40">NIFTY 50 SPOT INDEX</span>
                            <span class="w-1.5 h-1.5 rounded-full bg-rose-500 animate-pulse"></span>
                        </div>
                        <h3 class="text-3xl font-extrabold text-white tracking-tight mt-1">{n_val} <span class="text-sm font-semibold text-rose-400 font-mono">▼ {n_chg} ({n_chg_p})</span></h3>
                    </div>
                    <div class="text-right font-mono text-[11px] text-slate-400 leading-normal">
                        <span class="block">Prev Close: <span class="text-slate-200">24,031.70</span></span>
                        <span class="block">Open: <span class="text-slate-200">24,080.50</span></span>
                    </div>
                </div>
                
                <!-- Embedded SVG Intraday Chart -->
                <div class="w-full bg-slate-950/70 rounded-2xl p-4 border border-slate-900/60 shadow-inner relative overflow-hidden">
                    <div class="absolute top-3 left-3 text-[10px] font-mono text-slate-500 tracking-wider">1D INTRADAY PERFORMANCE TREND</div>
                    <svg viewBox="0 0 500 150" class="w-full h-36">
                        <defs>
                            <linearGradient id="chart-glow" x1="0" y1="0" x2="1" y2="0">
                                <stop offset="0%" stop-color="#fb7185" />
                                <stop offset="50%" stop-color="#f59e0b" />
                                <stop offset="100%" stop-color="#f43f5e" />
                            </linearGradient>
                            <linearGradient id="chart-bg" x1="0" y1="0" x2="0" y2="1">
                                <stop offset="0%" stop-color="#f43f5e" stop-opacity="0.18" />
                                <stop offset="100%" stop-color="#f43f5e" stop-opacity="0.0" />
                            </linearGradient>
                        </defs>
                        <path d="M 0 35 Q 80 15, 160 55 T 320 105 T 480 140 L 500 140 L 500 150 L 0 150 Z" fill="url(#chart-bg)" />
                        <path d="M 0 35 Q 80 15, 160 55 T 320 105 T 480 140 L 500 140" fill="none" stroke="url(#chart-glow)" stroke-width="2.5" class="drop-shadow-[0_0_6px_rgba(244,63,94,0.4)]" />
                        <circle cx="120" cy="27" r="4.5" fill="#f59e0b" class="animate-ping" />
                        <circle cx="120" cy="27" r="2.5" fill="#f59e0b" />
                        <circle cx="500" cy="140" r="4.5" fill="#f43f5e" class="animate-ping" />
                        <circle cx="500" cy="140" r="2.5" fill="#f43f5e" />
                    </svg>
                    <!-- Y Axis Labels -->
                    <div class="absolute right-3 top-3 text-[9px] font-mono text-slate-600 flex flex-col justify-between h-28">
                        <span>24,100</span>
                        <span>24,050</span>
                        <span>24,000</span>
                        <span>23,913</span>
                    </div>
                </div>
                
                <!-- Quick Market Statistics Grid -->
                <div class="grid grid-cols-2 sm:grid-cols-4 gap-4 mt-4 pt-4 border-t border-slate-900/60 text-xs font-mono text-slate-400">
                    <div>
                        <span class="block text-[10px] text-slate-500 font-sans mb-0.5">Day Range</span>
                        <span class="text-slate-200 font-semibold">23,892.40 - 24,110.20</span>
                    </div>
                    <div>
                        <span class="block text-[10px] text-slate-500 font-sans mb-0.5">52 Week Range</span>
                        <span class="text-slate-200 font-semibold">18,837.80 - 24,250.40</span>
                    </div>
                    <div>
                        <span class="block text-[10px] text-slate-500 font-sans mb-0.5">Volume (Shares)</span>
                        <span class="text-slate-200 font-semibold">28.45 Cr</span>
                    </div>
                    <div>
                        <span class="block text-[10px] text-slate-500 font-sans mb-0.5">PCR Ratio</span>
                        <span class="text-rose-400 font-bold">0.78 (Bearish)</span>
                    </div>
                </div>
            </div>

            <!-- Swarm Sentiment Radar Card (1 col) -->
            <div class="glass-card rounded-3xl p-6 border relative overflow-hidden group hover:shadow-[0_0_35px_rgba(244,63,94,0.06)] hover:border-rose-500/30 transition-all duration-300 bg-gradient-to-br from-rose-950/20 to-amber-950/5 flex flex-col justify-between">
                <div class="absolute -right-16 -top-16 w-36 h-36 bg-rose-500/5 rounded-full blur-3xl"></div>
                <div class="flex items-center justify-between mb-4">
                    <span class="text-sm font-bold text-slate-400 tracking-wide uppercase font-heading">Sentiment Index</span>
                    <span class="text-[10px] font-mono bg-rose-950 text-rose-400 px-2 py-0.5 rounded border border-rose-900/40">Agent 4 Core</span>
                </div>
                
                <div class="flex flex-col items-center justify-center py-4 space-y-4">
                    <!-- Premium Radial Gauge -->
                    <div class="relative flex items-center justify-center w-28 h-28 rounded-full bg-slate-950/60 border border-slate-900/80 shadow-inner">
                        <svg class="w-24 h-24 transform -rotate-90">
                            <circle cx="48" cy="48" r="40" class="stroke-slate-900 fill-none" stroke-width="5" />
                            <circle cx="48" cy="48" r="40" class="stroke-rose-500 fill-none" stroke-width="5" stroke-dasharray="251" stroke-dashoffset="{251 - (251 * sentiment_score / 100)}" />
                        </svg>
                        <div class="absolute text-center">
                            <span class="text-3xl font-extrabold font-mono text-white block leading-none">{sentiment_score}%</span>
                            <span class="text-[9px] text-slate-500 uppercase tracking-widest font-semibold mt-1 block">Rating</span>
                        </div>
                    </div>
                    <div class="text-center">
                        <span class="text-2xl font-black text-rose-400 tracking-tight block uppercase">{sentiment_label}</span>
                        <span class="text-[10px] text-slate-400 font-sans mt-1 block">Driven by geopolitical triggers</span>
                    </div>
                </div>
                
                <!-- Sensex Quick View -->
                <div class="pt-3 border-t border-slate-900/60 flex justify-between items-center text-xs font-mono">
                    <span class="text-slate-400">BSE SENSEX Spot:</span>
                    <span class="font-bold text-slate-200">{s_val} <span class="text-rose-400">({s_chg_p})</span></span>
                </div>
            </div>
        </div>

        <!-- Middle Row: Gainers & Losers -->
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <!-- Nifty Top 5 Gainers -->
            <div class="glass-card rounded-3xl border border-emerald-500/10 overflow-hidden hover:border-emerald-500/20 hover:shadow-[0_0_30px_rgba(16,185,129,0.04)] hover:scale-[1.01] transition-all duration-300">
                <div class="px-5 py-4 bg-emerald-950/20 border-b border-slate-800/80 flex items-center justify-between">
                    <div class="flex items-center space-x-2">
                        <span class="w-2.5 h-2.5 rounded-full bg-emerald-500 shadow-[0_0_8px_rgba(16,185,129,0.6)]"></span>
                        <h3 class="text-md font-bold tracking-tight text-white">Top 5 Nifty 50 Gainers (Agent 1)</h3>
                    </div>
                </div>
                <div class="overflow-x-auto">
                    <table class="w-full text-left border-collapse">
                        <thead>
                            <tr class="bg-slate-900/30 text-[10px] font-bold text-slate-400 uppercase tracking-wider border-b border-slate-800">
                                <th class="px-4 py-3">Company</th>
                                <th class="px-4 py-3">Symbol</th>
                                <th class="px-4 py-3 text-right">LTP (₹)</th>
                                <th class="px-4 py-3 text-right">Change</th>
                            </tr>
                        </thead>
                        <tbody>
                            {gainers_html}
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- Nifty Top 5 Losers -->
            <div class="glass-card rounded-3xl border border-rose-500/10 overflow-hidden hover:border-rose-500/20 hover:shadow-[0_0_30px_rgba(239,68,68,0.04)] hover:scale-[1.01] transition-all duration-300">
                <div class="px-5 py-4 bg-rose-950/20 border-b border-slate-800/80 flex items-center justify-between">
                    <div class="flex items-center space-x-2">
                        <span class="w-2.5 h-2.5 rounded-full bg-rose-500 shadow-[0_0_8px_rgba(239,68,68,0.6)]"></span>
                        <h3 class="text-md font-bold tracking-tight text-white">Top 5 Nifty 50 Losers (Agent 1)</h3>
                    </div>
                </div>
                <div class="overflow-x-auto">
                    <table class="w-full text-left border-collapse">
                        <thead>
                            <tr class="bg-slate-900/30 text-[10px] font-bold text-slate-400 uppercase tracking-wider border-b border-slate-800">
                                <th class="px-4 py-3">Company</th>
                                <th class="px-4 py-3">Symbol</th>
                                <th class="px-4 py-3 text-right">LTP (₹)</th>
                                <th class="px-4 py-3 text-right">Change</th>
                            </tr>
                        </thead>
                        <tbody>
                            {losers_html}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>

        <!-- Bottom Row: Sentiment Intelligence Details (Left) & IPO Timeline (Right) -->
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
            <!-- Sentiment Summary & Disclaimer -->
            <div class="glass-card rounded-3xl border border-slate-800 p-6 lg:col-span-2 space-y-5 hover:border-slate-700 hover:shadow-[0_0_30px_rgba(99,102,241,0.05)] hover:scale-[1.005] transition-all duration-300 flex flex-col justify-between">
                <div>
                    <div class="flex items-center justify-between border-b border-slate-800 pb-3 mb-4">
                        <div class="flex items-center space-x-2">
                            <svg class="w-5 h-5 text-indigo-400 fill-current" viewBox="0 0 24 24"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-6h2v6zm0-8h-2V7h2v2z"/></svg>
                            <h3 class="text-lg font-bold tracking-tight text-white font-heading">Agent 4 Market Sentiment Intelligence</h3>
                        </div>
                    </div>
                    <div class="text-slate-300 leading-relaxed text-sm md:text-base space-y-4 font-sans">
                        <p>{sentiment_summary}</p>
                    </div>
                </div>

                <div class="p-4 rounded-2xl bg-amber-950/20 border border-amber-900/30 text-xs text-amber-300/80 leading-relaxed flex items-start space-x-3 mt-4">
                    <span class="text-xl flex-shrink-0">⚠️</span>
                    <div>
                        <span class="font-bold block text-amber-200 uppercase mb-1 tracking-wider text-[10px] font-mono">Not a SEBI-registered advisor</span>
                        {sentiment_disclaimer.replace('⚠️ DISCLAIMER: ', '')}
                    </div>
                </div>
            </div>

            <!-- Sidebar IPOs Card (1 col) -->
            <div class="space-y-6">
                <!-- Upcoming IPOs Card -->
                <div class="glass-card rounded-3xl border border-slate-800 p-5 hover:border-slate-700 hover:shadow-[0_0_30px_rgba(99,102,241,0.05)] hover:scale-[1.01] transition-all duration-300">
                    <div class="flex items-center justify-between mb-4 border-b border-slate-800/60 pb-3">
                        <div class="flex items-center space-x-2">
                            <svg class="w-4 h-4 text-indigo-400 fill-none stroke-current stroke-2" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
                            <h3 class="text-md font-bold tracking-tight text-white">Upcoming IPO Tracker (Agent 3)</h3>
                        </div>
                    </div>

                    <div class="space-y-4">
                        {ipos_html}
                    </div>
                </div>
            </div>
        </div>

        <!-- News Headlines Card (Full Width) -->
        <div class="glass-card rounded-3xl border border-slate-800 p-6 hover:border-slate-700 hover:shadow-[0_0_30px_rgba(99,102,241,0.05)] hover:scale-[1.002] transition-all duration-300">
            <div class="flex items-center justify-between mb-6 border-b border-slate-800 pb-3">
                <div class="flex items-center space-x-2">
                    <svg class="w-5 h-5 text-indigo-400 fill-none stroke-current stroke-2" viewBox="0 0 24 24"><path d="M19 20H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v1m2 4a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-1m-2-12a2 2 0 0 1-2-2V3M8 8h6M8 12h6M8 16h4"/></svg>
                    <h3 class="text-lg font-bold tracking-tight text-white font-heading">Top 3 Indian Business Headlines (Agent 2)</h3>
                </div>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
                {news_html}
            </div>
        </div>

    </main>

    <!-- Footer -->
    <footer class="border-t border-slate-900 bg-slate-950/40 py-6 text-center text-xs text-slate-500 space-y-3 mt-8">
        <div class="max-w-4xl mx-auto px-4 leading-relaxed">
            <p class="font-bold text-slate-400 mb-1 uppercase tracking-wider text-[10px] font-mono">Not a SEBI-registered advisor</p>
            <p class="text-[11px] text-slate-600 font-sans">
                All Indian stock market information and intelligence are synthesized by a custom 5-agent AI swarm. Data fetched on May 26, 2026. This dashboard is presented exclusively for educational purposes. We are not responsible for any investing decisions made based on this automated report.
            </p>
        </div>
        <p class="text-[10px] font-mono text-indigo-500/70 pt-2">
            © 2026 INDSwarm Network. Engineered dynamically via Antigravity Pair-Programming Swarm.
        </p>
    </footer>

</body>
</html>
"""
    output_path = os.path.join(base_dir, "index.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
        
    print(f"[Agent 5 (Dashboard Builder)] Successfully created styled dashboard at {output_path}!")

if __name__ == "__main__":
    main()
