import os
import sys
import json
import subprocess
from datetime import datetime

class SwarmOrchestrator:
    def __init__(self):
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.data_dir = os.path.join(self.base_dir, "data")
        os.makedirs(self.data_dir, exist_ok=True)
        self.logs_path = os.path.join(self.data_dir, "swarm_logs.json")
        self.logs = []

    def log(self, agent, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = {
            "timestamp": timestamp,
            "agent": agent,
            "message": message
        }
        self.logs.append(log_entry)
        print(f"[{timestamp}] [{agent}] {message}")

    def save_logs(self):
        with open(self.logs_path, "w", encoding="utf-8") as f:
            json.dump(self.logs, f, indent=4)

    def execute_agent(self, script_name, agent_label):
        script_path = os.path.join(self.base_dir, script_name)
        self.log("Orchestrator", f"Spinning up {agent_label}...")
        
        try:
            # We execute python scripts as sub-processes
            result = subprocess.run(
                [sys.executable, script_path],
                cwd=self.base_dir,
                capture_output=True,
                text=True,
                check=True
            )
            
            # Parse agent stdout line by line and register log entries
            for line in result.stdout.strip().split("\n"):
                if line.strip():
                    # Strip any manual [Agent X] prefix if we write it to swarm logs
                    cleaned_line = line.strip()
                    if cleaned_line.startswith("["):
                        # Extract message after prefix if matched
                        parts = cleaned_line.split("]", 1)
                        if len(parts) > 1:
                            cleaned_line = parts[1].strip()
                    self.log(agent_label, cleaned_line)
                    
        except subprocess.CalledProcessError as e:
            self.log("Orchestrator", f"FATAL: {agent_label} failed with exit code {e.returncode}!")
            self.log("Orchestrator", f"Error output:\n{e.stderr}")
            self.save_logs()
            sys.exit(1)

    def run(self):
        print("=" * 70)
        print("      INITIALIZING 5-AGENT MODULAR STOCK DASHBOARD SWARM")
        print("=" * 70)
        
        self.log("Orchestrator", "Verifying directory nodes...")
        
        # 1. Execute Agent 1
        self.execute_agent("agent_1.py", "Agent 1 (Nifty Fetcher)")
        print("-" * 70)
        
        # 2. Execute Agent 2
        self.execute_agent("agent_2.py", "Agent 2 (Headline Fetcher)")
        print("-" * 70)
        
        # 3. Execute Agent 3
        self.execute_agent("agent_3.py", "Agent 3 (IPO Fetcher)")
        print("-" * 70)
        
        # 4. Execute Agent 4
        self.execute_agent("agent_4.py", "Agent 4 (Sentiment Analyzer)")
        print("-" * 70)
        
        # Save Swarm logs before building HTML, so Agent 5 can read and embed them
        self.log("Orchestrator", "Compiling execution telemetry logs...")
        self.save_logs()
        print("-" * 70)
        
        # 5. Execute Agent 5
        self.execute_agent("agent_5.py", "Agent 5 (Dashboard Builder)")
        
        # Save logs one final time including Agent 5 finish
        self.log("Orchestrator", "Swarm mission completed successfully. Generation complete.")
        self.save_logs()
        
        print("=" * 70)
        print("         SWARM ORCHESTRATION COMPLETED SUCCESSFULLY")
        print("=" * 70)

if __name__ == "__main__":
    orchestrator = SwarmOrchestrator()
    orchestrator.run()
