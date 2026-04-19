#!/usr/bin/env python3
"""
Setup script for Jobbie Python Backend
Configures environment and starts the FastAPI development server
"""

import os
import sys
import subprocess
import platform


def main():
    print("=" * 60)
    print("Jobbie Python Backend Setup")
    print("=" * 60)

    # Check Python version
    if sys.version_info < (3, 9):
        print("❌ Python 3.9+ is required")
        sys.exit(1)
    print(f"✓ Python {sys.version.split()[0]} found")

    # Check if venv already exists
    venv_path = "venv"
    if not os.path.exists(venv_path):
        print("\nCreating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", venv_path], check=True)
        print("✓ Virtual environment created")
    else:
        print(f"✓ Virtual environment already exists")

    # Activate venv and install dependencies
    print("\nInstalling dependencies...")
    if platform.system() == "Windows":
        pip_exe = os.path.join(venv_path, "Scripts", "pip")
    else:
        pip_exe = os.path.join(venv_path, "bin", "pip")

    subprocess.run([pip_exe, "install", "-r", "requirements.txt"], check=True)
    print("✓ Dependencies installed")

    # Check for .env file
    if not os.path.exists(".env"):
        print("\n⚠️  .env file not found!")
        print("Creating .env from .env.example...")
        with open(".env.example", "r") as example:
            env_content = example.read()
        with open(".env", "w") as env_file:
            env_file.write(env_content)
        print("""
✓ .env file created from template

⚠️  IMPORTANT: Update .env with your values:
  - DATABASE_URL: Your Supabase PostgreSQL connection string
  - JWT_SECRET_KEY: A secure random string (min 32 characters)

Once updated, run this script again to start the server.
""")
        sys.exit(0)

    # Load and validate .env
    print("\nValidating .env configuration...")
    database_url = os.getenv("DATABASE_URL")
    jwt_secret = os.getenv("JWT_SECRET_KEY")

    if not database_url:
        print("❌ DATABASE_URL not set in .env")
        sys.exit(1)
    print("✓ DATABASE_URL configured")

    if not jwt_secret or len(jwt_secret) < 32:
        print("❌ JWT_SECRET_KEY must be at least 32 characters")
        sys.exit(1)
    print("✓ JWT_SECRET_KEY configured")

    # Start development server
    print("\n" + "=" * 60)
    print("Starting FastAPI Development Server")
    print("=" * 60)
    print(f"API Documentation: http://localhost:8000/docs")
    print(f"Health Check: http://localhost:8000/health")
    print(f"Press Ctrl+C to stop the server")
    print("=" * 60 + "\n")

    if platform.system() == "Windows":
        python_exe = os.path.join(venv_path, "Scripts", "python")
    else:
        python_exe = os.path.join(venv_path, "bin", "python")

    subprocess.run(
        [python_exe, "-m", "uvicorn", "app.main:app", "--reload"],
        check=False
    )


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nServer stopped.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        sys.exit(1)
