#!/usr/bin/env python3
"""
Simple script to start the frontend server
"""

import subprocess
import sys
import os

def main():
    """Start the frontend server"""
    print("🌐 Starting Medicine Prescription Verification Frontend...")
    
    # Change to frontend directory
    frontend_dir = os.path.join(os.path.dirname(__file__), 'frontend')
    
    if not os.path.exists(frontend_dir):
        print(f"❌ Frontend directory not found: {frontend_dir}")
        return
    
    os.chdir(frontend_dir)
    print(f"📁 Working directory: {os.getcwd()}")
    
    try:
        # Start frontend with streamlit
        print("🔧 Starting Streamlit server...")
        print("📱 Frontend will be available at: http://localhost:8501")
        print("\n⚠️  Press Ctrl+C to stop the server")
        
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run', 'app.py',
            '--server.port', '8501', '--server.address', 'localhost'
        ])
        
    except KeyboardInterrupt:
        print("\n👋 Frontend server stopped!")
    except Exception as e:
        print(f"❌ Error starting frontend: {e}")

if __name__ == "__main__":
    main()
