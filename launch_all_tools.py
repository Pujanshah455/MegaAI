"""
MegaAI Tool Launcher
Launches all 10 AI tools on different ports
"""
import subprocess
import sys
import time
import os
from pathlib import Path

# Define all tools with their configurations
TOOLS = [
    {
        'name': 'Health Assistant',
        'port': 8501,
        'script': 'AI Health assitant/app.py',
        'type': 'streamlit'
    },
    {
        'name': 'Finance Advisor',
        'port': 8510,
        'script': 'AI Finance Advisor/finance_advisor_streamlit.py',
        'type': 'streamlit'
    },
    {
        'name': 'Stock Price Predictor',
        'port': 8503,
        'script': 'AI Stock Price Prediction/stock_predictor.py',
        'type': 'streamlit'
    },
    {
        'name': 'Spam Detection',
        'port': 8504,
        'script': 'AI-Spam Detection/spam_detection_app.py',
        'type': 'streamlit'
    },
    {
        'name': 'Resume Screening',
        'port': 8505,
        'script': 'AI-Resume Screening-App/app.py',
        'type': 'streamlit'
    },
    {
        'name': 'Image Caption Generator',
        'port': 8506,
        'script': 'Image Caption Generator/app.py',
        'type': 'streamlit'
    },
    {
        'name': 'Astro-AI Kundli',
        'port': 8507,
        'script': 'astro_kundli.py',
        'type': 'streamlit'
    },
    {
        'name': 'AI Chatbot',
        'port': 8508,
        'script': 'ai_chatbot.py',
        'type': 'streamlit'
    },
    {
        'name': 'Sentiment Analysis',
        'port': 8509,
        'script': 'sentiment_analysis_app.py',
        'type': 'streamlit'
    },

    {
        'name': 'Flask API Server',
        'port': 5000,
        'script': 'api_server.py',
        'type': 'flask'
    }
]

class ToolLauncher:
    def __init__(self):
        self.processes = []
        self.base_dir = Path(__file__).parent
        
    def launch_streamlit_app(self, tool):
        """Launch a Streamlit application"""
        script_path = self.base_dir / tool['script']
        
        if not script_path.exists():
            print(f"❌ Error: {script_path} not found!")
            return None
            
        print(f"🚀 Launching {tool['name']} on port {tool['port']}...")
        
        # Change to the script's directory for proper module loading
        script_dir = script_path.parent
        script_name = script_path.name
        
        cmd = [
            sys.executable, '-m', 'streamlit', 'run',
            script_name,
            '--server.port', str(tool['port']),
            '--server.headless', 'true',
            '--browser.gatherUsageStats', 'false'
        ]
        
        try:
            process = subprocess.Popen(
                cmd,
                cwd=str(script_dir),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                creationflags=subprocess.CREATE_NEW_CONSOLE if sys.platform == 'win32' else 0
            )
            print(f"✅ {tool['name']} started successfully at http://localhost:{tool['port']}")
            return process
        except Exception as e:
            print(f"❌ Error launching {tool['name']}: {e}")
            return None
    
    def launch_flask_app(self, tool):
        """Launch Flask API server"""
        script_path = self.base_dir / tool['script']
        
        if not script_path.exists():
            print(f"❌ Error: {script_path} not found!")
            return None
            
        print(f"🚀 Launching {tool['name']} on port {tool['port']}...")
        
        cmd = [sys.executable, str(script_path)]
        
        try:
            process = subprocess.Popen(
                cmd,
                cwd=str(self.base_dir),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                creationflags=subprocess.CREATE_NEW_CONSOLE if sys.platform == 'win32' else 0
            )
            print(f"✅ {tool['name']} started successfully at http://localhost:{tool['port']}")
            return process
        except Exception as e:
            print(f"❌ Error launching {tool['name']}: {e}")
            return None
    
    def launch_all(self):
        """Launch all tools"""
        print("=" * 60)
        print("🌟 MegaAI Tool Launcher")
        print("=" * 60)
        print()
        
        for tool in TOOLS:
            if tool['type'] == 'streamlit':
                process = self.launch_streamlit_app(tool)
            elif tool['type'] == 'flask':
                process = self.launch_flask_app(tool)
            else:
                print(f"⚠️  Unknown tool type: {tool['type']}")
                continue
                
            if process:
                self.processes.append({
                    'name': tool['name'],
                    'process': process,
                    'port': tool['port']
                })
            
            # Small delay between launches
            time.sleep(2)
        
        print()
        print("=" * 60)
        print("✅ All tools launched successfully!")
        print("=" * 60)
        print()
        print("📋 Tool URLs:")
        print("-" * 60)
        for proc_info in self.processes:
            print(f"  • {proc_info['name']:<25} http://localhost:{proc_info['port']}")
        print("-" * 60)
        print()
        print("📝 Main Landing Page: Open index.html in your browser")
        print()
        print("⚠️  Keep this window open to keep all tools running")
        print("   Press Ctrl+C to stop all tools")
        print()
        
        try:
            # Keep the script running
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\n🛑 Shutting down all tools...")
            self.shutdown()
    
    def shutdown(self):
        """Shutdown all launched processes"""
        for proc_info in self.processes:
            try:
                print(f"  Stopping {proc_info['name']}...")
                proc_info['process'].terminate()
                proc_info['process'].wait(timeout=5)
            except Exception as e:
                print(f"  Error stopping {proc_info['name']}: {e}")
        
        print("\n✅ All tools stopped. Goodbye!")

if __name__ == "__main__":
    launcher = ToolLauncher()
    launcher.launch_all()