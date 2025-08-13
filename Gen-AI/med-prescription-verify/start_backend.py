#!/usr/bin/env python3
"""
Simple script to start the backend server
"""

import subprocess
import sys
import os

def main():
    """Start the backend server"""
    print("🚀 Starting Medicine Prescription Verification Backend...")
    
    # Change to backend directory
    backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
    
    if not os.path.exists(backend_dir):
        print(f"❌ Backend directory not found: {backend_dir}")
        return
    
    os.chdir(backend_dir)
    print(f"📁 Working directory: {os.getcwd()}")
    
    try:
        # Start backend with uvicorn
        print("🔧 Starting uvicorn server...")
        print("📱 Backend will be available at: http://localhost:8000")
        print("📚 API docs will be available at: http://localhost:8000/docs")
        print("\n⚠️  Press Ctrl+C to stop the server")
        
        subprocess.run([
            sys.executable, '-m', 'uvicorn', 'main:app', 
            '--reload', '--host', '0.0.0.0', '--port', '8000'
        ])
        
    except KeyboardInterrupt:
        print("\n👋 Backend server stopped!")
    except Exception as e:
        print(f"❌ Error starting backend: {e}")

if __name__ == "__main__":
    main()
