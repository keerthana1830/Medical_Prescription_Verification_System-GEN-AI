#!/usr/bin/env python3
"""
Automated System Startup Script
Starts both backend and frontend with dependency checks
"""

import subprocess
import sys
import time
import os
import platform

def check_dependencies():
    """Check if required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    required_packages = [
        'fastapi',
        'uvicorn', 
        'streamlit',
        'pandas',
        'transformers',
        'torch',
        'PyPDF2',
        'requests',
        'PIL'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'PIL':
                import PIL
                print(f"✅ {package}: {PIL.__version__}")
            else:
                __import__(package)
                print(f"✅ {package}: Installed")
        except ImportError:
            print(f"❌ {package}: Not installed")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n📥 Installing missing packages: {', '.join(missing_packages)}")
        try:
            subprocess.run([sys.executable, '-m', 'pip', 'install'] + missing_packages, check=True)
            print("✅ All packages installed successfully!")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install packages: {e}")
            return False
    
    return True

def start_backend():
    """Start the FastAPI backend"""
    print("\n🚀 Starting backend server...")
    
    backend_dir = os.path.join(os.path.dirname(__file__), 'backend')
    
    if not os.path.exists(backend_dir):
        print(f"❌ Backend directory not found: {backend_dir}")
        return False
    
    try:
        # Start backend with uvicorn
        backend_process = subprocess.Popen(
            [sys.executable, '-m', 'uvicorn', 'main:app', '--reload', '--host', '0.0.0.0', '--port', '8000'],
            cwd=backend_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        # Wait a bit for backend to start
        time.sleep(5)
        
        # Check if backend is running
        if backend_process.poll() is None:
            print("✅ Backend server started successfully!")
            return backend_process
        else:
            print("❌ Backend server failed to start")
            return False
            
    except Exception as e:
        print(f"❌ Error starting backend: {e}")
        return False

def start_frontend():
    """Start the Streamlit frontend"""
    print("\n🌐 Starting frontend...")
    
    frontend_dir = os.path.join(os.path.dirname(__file__), 'frontend')
    frontend_script = os.path.join(frontend_dir, 'app.py')
    
    if not os.path.exists(frontend_script):
        print(f"❌ Frontend script not found: {frontend_script}")
        return False
    
    try:
        # Start frontend in background
        frontend_process = subprocess.Popen(
            [sys.executable, '-m', 'streamlit', 'run', frontend_script, '--server.port', '8501'],
            cwd=frontend_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        # Wait a bit for frontend to start
        time.sleep(5)
        
        # Check if frontend is running
        if frontend_process.poll() is None:
            print("✅ Frontend started successfully!")
            return frontend_process
        else:
            print("❌ Frontend failed to start")
            return False
            
    except Exception as e:
        print(f"❌ Error starting frontend: {e}")
        return False

def main():
    """Main startup function"""
    print("🏥 Medicine Prescription Verification System")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        print("❌ Dependency check failed. Please install missing packages manually.")
        return
    
    # Start backend
    backend_process = start_backend()
    if not backend_process:
        print("❌ Failed to start backend. Exiting.")
        return
    
    # Start frontend
    frontend_process = start_frontend()
    if not frontend_process:
        print("❌ Failed to start frontend. Stopping backend.")
        backend_process.terminate()
        return
    
    print("\n🎉 System started successfully!")
    print("\n📱 Access the application:")
    print("   Frontend: http://localhost:8501")
    print("   Backend API: http://localhost:8000")
    print("   API Docs: http://localhost:8000/docs")
    
    print("\n💡 Usage:")
    print("   - Use text input for prescription details")
    print("   - Upload PDF files with selectable text")
    print("   - Check for drug interactions and safety")
    
    print("\n⚠️  To stop the system:")
    print("   - Press Ctrl+C in this terminal")
    print("   - Or close the terminal window")
    
    try:
        # Keep the script running
        while True:
            time.sleep(1)
            
            # Check if processes are still running
            if backend_process.poll() is not None:
                print("❌ Backend process stopped unexpectedly")
                break
                
            if frontend_process.poll() is not None:
                print("❌ Frontend process stopped unexpectedly")
                break
                
    except KeyboardInterrupt:
        print("\n🛑 Stopping system...")
        
        # Terminate processes
        if backend_process:
            backend_process.terminate()
            print("✅ Backend stopped")
            
        if frontend_process:
            frontend_process.terminate()
            print("✅ Frontend stopped")
            
        print("👋 System stopped successfully!")

if __name__ == "__main__":
    main()
