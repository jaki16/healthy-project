"""
Script untuk membuat struktur folder project HealthTrack AI
Jalankan: python setup_project.py
"""
import os
import sys

def create_directory_structure():
    """Membuat struktur folder lengkap untuk project"""
    
    directories = [
        # Source code
        "src",
        "src/core",
        "src/ui",
        "src/ui/windows",
        "src/ui/pages",
        "src/ui/widgets",
        "src/ui/dialogs",
        "src/ui/resources",
        "src/models",
        "src/controllers",
        "src/services",
        "src/utils",
        "src/resources",
        "src/resources/icons",
        "src/resources/images",
        "src/resources/fonts",
        "src/resources/qss",
        
        # Data
        "data",
        "data/database",
        "data/cache",
        "data/exports",
        
        # Tests
        "tests",
        "tests/unit",
        "tests/integration",
        
        # Documentation
        "docs",
        "docs/api",
        "docs/user_guide",
        
        # Scripts
        "scripts",
        
        # Logs
        "logs",
    ]
    
    print("🚀 Creating HealthTrack AI Project Structure...\n")
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        
        # Buat __init__.py untuk Python packages
        if directory.startswith("src/"):
            init_file = os.path.join(directory, "__init__.py")
            if not os.path.exists(init_file):
                with open(init_file, "w") as f:
                    f.write(f'"""{directory.split("/")[-1].title()} module"""\n')
        
        print(f"✅ Created: {directory}/")
    
    print("\n✨ Project structure created successfully!")

def create_initial_files():
    """Membuat file-file awal yang diperlukan"""
    
    files = {
        # Main entry point
        "src/main.py": '''"""
HealthTrack AI Pro - Main Entry Point
"""
import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from core.app import HealthTrackApp

def main():
    """Main function"""
    # Enable High DPI scaling
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )
    
    app = QApplication(sys.argv)
    app.setApplicationName("HealthTrack AI Pro")
    app.setOrganizationName("HealthTrack")
    
    # Start application
    health_app = HealthTrackApp()
    health_app.run()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
''',
        
        # App core
        "src/core/app.py": '''"""
Application core class
"""
from PyQt6.QtWidgets import QApplication
from ui.windows.splash_screen import SplashScreen
from ui.windows.main_window import MainWindow

class HealthTrackApp:
    """Main application class"""
    
    def __init__(self):
        self.main_window = None
        self.splash = None
    
    def run(self):
        """Run the application"""
        # Show splash screen
        self.splash = SplashScreen()
        self.splash.show()
        
        # Initialize main window
        self.main_window = MainWindow()
        
        # Close splash and show main window
        self.splash.finish(self.main_window)
        self.main_window.show()
''',
        
        # Config
        "src/core/config.py": '''"""
Application configuration
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_DIR = BASE_DIR / "data"
DATABASE_DIR = DATA_DIR / "database"
CACHE_DIR = DATA_DIR / "cache"
RESOURCES_DIR = BASE_DIR / "src" / "resources"

# Database
DATABASE_PATH = DATABASE_DIR / "healthtrack.db"

# API Keys (from .env file)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

# App Settings
APP_VERSION = "1.0.0"
APP_NAME = "HealthTrack AI Pro"
COMPANY_NAME = "HealthTrack"

# Theme
DEFAULT_THEME = "dark"  # 'dark' or 'light'

# AI Settings
AI_MODEL = "gpt-4"
AI_TEMPERATURE = 0.7
AI_MAX_TOKENS = 1000

# Smartwatch Settings
SYNC_INTERVAL = 300  # seconds (5 minutes)
REALTIME_UPDATE_INTERVAL = 5  # seconds

# Health Targets (default)
DEFAULT_STEPS_GOAL = 10000
DEFAULT_CALORIES_GOAL = 2000
DEFAULT_WATER_GOAL = 2000  # ml
DEFAULT_SLEEP_GOAL = 8  # hours
''',
        
        # Requirements.txt
        "requirements.txt": '''# GUI Framework
PyQt6==6.6.1
PyQt6-Charts==6.6.0
PyQt6-WebEngine==6.6.0
PyQt6-Multimedia==6.6.0

# Database
SQLAlchemy==2.0.23
alembic==1.13.0

# AI & ML
openai==1.3.0
anthropic==0.8.0
langchain==0.0.350
langchain-community==0.0.38

# Computer Vision
opencv-python==4.8.1
ultralytics==8.0.220
Pillow==10.1.0
numpy==1.26.2

# Smartwatch Integration
requests==2.31.0
requests-oauthlib==1.3.1
websockets==12.0
aiohttp==3.9.1

# Data & Visualization
pandas==2.1.4
matplotlib==3.8.2
seaborn==0.13.0

# Utilities
python-dotenv==1.0.0
cryptography==41.0.7
APScheduler==3.10.4
loguru==0.7.2
pydantic==2.5.0

# Development
pytest==7.4.3
pytest-qt==4.2.0
black==23.12.0
pylint==3.0.3
''',
        
        # .env.example
        ".env.example": '''# API Keys
OPENAI_API_KEY=your_openai_api_key_here
ANTHROPIC_API_KEY=your_anthropic_api_key_here

# Smartwatch APIs
FITBIT_CLIENT_ID=your_fitbit_client_id
FITBIT_CLIENT_SECRET=your_fitbit_client_secret
GARMIN_API_KEY=your_garmin_api_key

# Database (optional, defaults to SQLite)
DATABASE_URL=sqlite:///data/database/healthtrack.db

# Development
DEBUG=True
LOG_LEVEL=INFO
''',
        
        # .gitignore
        ".gitignore": '''# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/

# PyQt
*.pyc
*.pyo
*.ui
*.qrc

# IDE
.vscode/
.idea/
*.swp
*.swo

# Data
data/database/*.db
data/cache/*
logs/*.log

# Environment
.env

# OS
.DS_Store
Thumbs.db

# Build
build/
dist/
*.egg-info/
''',
        
        # README.md
        "README.md": '''# HealthTrack AI Pro

🏥 Aplikasi kesehatan pintar berbasis PyQt6 dengan AI Assistant dan Smartwatch Integration

## Features

- 🤖 AI Health Assistant
- ⌚ Real-time Smartwatch Sync
- 📊 Advanced Health Analytics
- 🍎 Food Recognition AI
- 📈 Interactive Charts & Visualizations
- 🌙 Dark/Light Theme
- 📱 Activity Auto-Detection

## Installation

```bash
# Clone repository
git clone <your-repo-url>
cd HealthTrack-AI-PyQt6

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt

# Setup environment variables
cp .env.example .env
# Edit .env with your API keys

# Initialize database
python scripts/init_db.py

# Run application
python src/main.py
```

## Development

```bash
# Run tests
pytest

# Format code
black src/

# Lint code
pylint src/
```

## License

MIT License

## Author

Your Name
''',
    }
    
    print("\n📝 Creating initial files...\n")
    
    for filepath, content in files.items():
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"✅ Created: {filepath}")
    
    print("\n✨ Initial files created successfully!")

def create_git_repo():
    """Initialize git repository"""
    import subprocess
    
    print("\n🔧 Initializing Git repository...")
    
    try:
        subprocess.run(["git", "init"], check=True)
        subprocess.run(["git", "add", "."], check=True)
        subprocess.run(["git", "commit", "-m", "Initial commit: Project structure"], check=True)
        print("✅ Git repository initialized!")
    except subprocess.CalledProcessError:
        print("⚠️  Git not found or error occurred. Skipping git initialization.")
    except FileNotFoundError:
        print("⚠️  Git not installed. Skipping git initialization.")

def main():
    """Main setup function"""
    print("""
    ╔═══════════════════════════════════════════════════════╗
    ║                                                       ║
    ║         HealthTrack AI Pro - Project Setup           ║
    ║                                                       ║
    ╚═══════════════════════════════════════════════════════╝
    """)
    
    # Create directory structure
    create_directory_structure()
    
    # Create initial files
    create_initial_files()
    
    # Initialize git
    response = input("\n🔧 Initialize Git repository? (y/n): ")
    if response.lower() == 'y':
        create_git_repo()
    
    print("""
    
    ✨ Setup Complete! ✨
    
    Next steps:
    1. Activate virtual environment: venv\\Scripts\\activate (Windows) or source venv/bin/activate (Linux/Mac)
    2. Install dependencies: pip install -r requirements.txt
    3. Copy .env.example to .env and add your API keys
    4. Run the application: python src/main.py
    
    Happy coding! 🚀
    """)

if __name__ == "__main__":
    main()