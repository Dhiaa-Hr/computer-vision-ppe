import os
import subprocess
import webbrowser
import time
import sys
import socket

def is_port_in_use(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('localhost', port)) == 0

def main():
    print("\n" + "="*50)
    print("SafetyVision AI - Starting Professional Modular Platform")
    print("="*50)
    
    port = 8000
    if is_port_in_use(port):
        print(f"Warning: Port {port} is already in use. Please stop other services.")
    
    # Path to venv python
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    venv_python = os.path.join(root_dir, "venv_ppe", "Scripts", "python.exe")
    if not os.path.exists(venv_python):
        print("x Virtual environment 'venv_ppe' not found.")
        sys.exit(1)
        
    print(f"v Using environment: {venv_python}")
    print(f"v Starting modular FastAPI app at http://localhost:{port}")
    
    # Start the server using the new modular structure: app.main:app
    cmd = [venv_python, "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", str(port)]
    
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    process = subprocess.Popen(cmd, cwd=backend_dir)
    
    # Wait a bit for server to start
    time.sleep(4)
    
    print("\n" + "="*50)
    print(f"SafetyVision AI is LIVE!")
    print(f"ACCESS DASHBOARD: http://localhost:{port}")
    print("="*50 + "\n")
    
    # Open browser
    webbrowser.open(f"http://localhost:{port}")
    
    try:
        process.wait()
    except KeyboardInterrupt:
        print("\n🛑 Stopping SafetyVision AI...")
        process.terminate()

if __name__ == "__main__":
    main()
