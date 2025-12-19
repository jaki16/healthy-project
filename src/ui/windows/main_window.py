"""
Main Window dengan Sidebar Navigation
Updated: Dashboard, Nutrition, Activity Integration
File: src/ui/windows/main_window.py
"""

from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                              QStackedWidget, QPushButton, QLabel, QFrame)
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve, QSize, pyqtSignal
from PyQt6.QtGui import QFont, QIcon

# Import pages with error handling
try:
    from ui.pages.dashboard import DashboardPage
    DASHBOARD_AVAILABLE = True
except ImportError:
    print("⚠️  Warning: Dashboard not found. Using placeholder.")
    DASHBOARD_AVAILABLE = False

try:
    from ui.pages.nutrition_page import NutritionPage
    NUTRITION_AVAILABLE = True
except ImportError:
    # Try alternative import name
    try:
        from ui.pages.nutrition import NutritionPage
        NUTRITION_AVAILABLE = True
    except ImportError:
        print("⚠️  Warning: Nutrition page not found. Using placeholder.")
        NUTRITION_AVAILABLE = False

try:
    from ui.pages.activity_page import ActivityPage
    ACTIVITY_AVAILABLE = True
except ImportError:
    print("⚠️  Warning: Activity page not found. Using placeholder.")
    ACTIVITY_AVAILABLE = False


class NavButton(QPushButton):
    """Custom navigation button"""
    
    def __init__(self, text, icon_text="", parent=None):
        super().__init__(parent)
        self.setText(f"{icon_text}  {text}")
        self.setCheckable(True)
        self.setMinimumHeight(50)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        
        # Set font
        font = QFont("Segoe UI", 11)
        self.setFont(font)
        
        self.setStyleSheet("""
            NavButton {
                background-color: transparent;
                color: #CCCCCC;
                text-align: left;
                padding-left: 30px;
                border: none;
                border-left: 3px solid transparent;
            }
            NavButton:hover {
                background-color: rgba(255, 255, 255, 0.05);
                color: #FFFFFF;
            }
            NavButton:checked {
                background-color: rgba(0, 191, 165, 0.15);
                color: #00BFA5;
                border-left: 3px solid #00BFA5;
            }
        """)


class Sidebar(QFrame):
    """Sidebar navigation"""
    
    page_changed = pyqtSignal(int)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedWidth(280)
        self.setObjectName("sidebar")
        self.setup_ui()
    
    def setup_ui(self):
        """Setup sidebar UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Header
        header = QWidget()
        header.setFixedHeight(80)
        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(20, 20, 20, 20)
        
        logo = QLabel("HealthTrack AI")
        logo.setStyleSheet("color: #00BFA5; font-size: 20px; font-weight: bold;")
        header_layout.addWidget(logo)
        
        tagline = QLabel("Pro")
        tagline.setStyleSheet("color: #888888; font-size: 12px;")
        header_layout.addWidget(tagline)
        
        layout.addWidget(header)
        
        # Separator
        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setStyleSheet("background-color: rgba(255, 255, 255, 0.1);")
        separator.setFixedHeight(1)
        layout.addWidget(separator)
        
        # Navigation buttons
        layout.addSpacing(20)
        
        nav_items = [
            ("Dashboard", "🏠", 0),
            ("Nutrition", "🍎", 1),
            ("Activity", "🏃", 2),
            ("Health", "❤️", 3),
            ("AI Assistant", "🤖", 4),
            ("Devices", "⌚", 5),
            ("Reports", "📊", 6),
            ("Settings", "⚙️", 7),
        ]
        
        self.nav_buttons = []
        for name, icon, index in nav_items:
            btn = NavButton(name, icon)
            btn.clicked.connect(lambda checked, i=index: self.on_nav_clicked(i))
            layout.addWidget(btn)
            self.nav_buttons.append(btn)
        
        layout.addStretch()
        
        # User info at bottom
        user_section = QWidget()
        user_section.setFixedHeight(80)
        user_layout = QVBoxLayout(user_section)
        user_layout.setContentsMargins(20, 10, 20, 10)
        
        user_name = QLabel("👤 John Doe")
        user_name.setStyleSheet("color: #CCCCCC; font-size: 13px; font-weight: bold;")
        user_layout.addWidget(user_name)
        
        user_status = QLabel("Premium Member")
        user_status.setStyleSheet("color: #00BFA5; font-size: 11px;")
        user_layout.addWidget(user_status)
        
        layout.addWidget(user_section)
        
        # Set sidebar style
        self.setStyleSheet("""
            #sidebar {
                background-color: #252525;
                border-right: 1px solid rgba(255, 255, 255, 0.1);
            }
        """)
        
        # Set dashboard as default
        self.nav_buttons[0].setChecked(True)
    
    def on_nav_clicked(self, index):
        """Handle navigation button click"""
        # Uncheck all buttons
        for btn in self.nav_buttons:
            btn.setChecked(False)
        
        # Check clicked button
        self.nav_buttons[index].setChecked(True)
        
        # Emit signal
        self.page_changed.emit(index)


class PlaceholderPage(QWidget):
    """Placeholder page for development"""
    
    def __init__(self, title, parent=None):
        super().__init__(parent)
        self.title = title
        self.setup_ui()
    
    def setup_ui(self):
        """Setup placeholder UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Title
        title = QLabel(self.title)
        title.setStyleSheet("""
            font-size: 32px;
            font-weight: bold;
            color: #00BFA5;
        """)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        # Description
        desc = QLabel("This page is under development")
        desc.setStyleSheet("""
            font-size: 16px;
            color: #888888;
            margin-top: 20px;
        """)
        desc.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(desc)
        
        # Coming soon
        coming = QLabel("✨ Coming Soon ✨")
        coming.setStyleSheet("""
            font-size: 24px;
            color: #CCCCCC;
            margin-top: 40px;
        """)
        coming.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(coming)


class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HealthTrack AI Pro")
        self.setGeometry(100, 50, 1400, 900)
        self.setMinimumSize(1200, 700)
        self.setup_ui()
        self.apply_styles()
    
    def setup_ui(self):
        """Setup main window UI"""
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Sidebar
        self.sidebar = Sidebar()
        self.sidebar.page_changed.connect(self.switch_page)
        main_layout.addWidget(self.sidebar)
        
        # Content area
        self.content_stack = QStackedWidget()
        main_layout.addWidget(self.content_stack)
        
        # Add pages
        self.add_pages()
    
    def add_pages(self):
        """Add pages to content stack"""
        
        print("\n" + "="*60)
        print("📦 Loading Pages...")
        print("="*60)
        
        # Page 0: Dashboard
        if DASHBOARD_AVAILABLE:
            try:
                self.dashboard_page = DashboardPage()
                self.content_stack.addWidget(self.dashboard_page)
                print("✓ Dashboard page loaded successfully!")
            except Exception as e:
                print(f"✗ Error loading Dashboard: {e}")
                import traceback
                traceback.print_exc()
                self.content_stack.addWidget(PlaceholderPage("Dashboard"))
        else:
            self.content_stack.addWidget(PlaceholderPage("Dashboard"))
        
        # Page 1: Nutrition
        if NUTRITION_AVAILABLE:
            try:
                self.nutrition_page = NutritionPage()
                self.content_stack.addWidget(self.nutrition_page)
                print("✓ Nutrition page loaded successfully!")
            except Exception as e:
                print(f"✗ Error loading Nutrition: {e}")
                import traceback
                traceback.print_exc()
                self.content_stack.addWidget(PlaceholderPage("Nutrition"))
        else:
            self.content_stack.addWidget(PlaceholderPage("Nutrition"))
        
        # Page 2: Activity (NEW!)
        if ACTIVITY_AVAILABLE:
            try:
                self.activity_page = ActivityPage()
                self.content_stack.addWidget(self.activity_page)
                print("✓ Activity page loaded successfully!")
            except Exception as e:
                print(f"✗ Error loading Activity: {e}")
                import traceback
                traceback.print_exc()
                self.content_stack.addWidget(PlaceholderPage("Activity"))
        else:
            self.content_stack.addWidget(PlaceholderPage("Activity"))
        
        # Page 3-7: Placeholder pages
        placeholder_pages = [
            "Health",        # Page 3
            "AI Assistant",  # Page 4
            "Devices",       # Page 5
            "Reports",       # Page 6
            "Settings"       # Page 7
        ]
        
        for page_title in placeholder_pages:
            page = PlaceholderPage(page_title)
            self.content_stack.addWidget(page)
        
        print("="*60)
        print(f"✓ Total pages loaded: {self.content_stack.count()}")
        print("="*60 + "\n")
    
    def switch_page(self, index):
        """Switch to different page"""
        if index >= self.content_stack.count():
            print(f"⚠️  Warning: Page index {index} out of range")
            return
        
        # Debug info
        page_names = ["Dashboard", "Nutrition", "Activity", "Health", 
                     "AI Assistant", "Devices", "Reports", "Settings"]
        if index < len(page_names):
            print(f"→ Switching to: {page_names[index]}")
        
        # Simple switch (more reliable)
        self.content_stack.setCurrentIndex(index)
        
        # Optional: Enable animation by uncommenting below
        """
        # Get current widget
        current_widget = self.content_stack.currentWidget()
        
        # Create fade out animation
        self.fade_animation = QPropertyAnimation(current_widget, b"windowOpacity")
        self.fade_animation.setDuration(150)
        self.fade_animation.setStartValue(1.0)
        self.fade_animation.setEndValue(0.0)
        self.fade_animation.setEasingCurve(QEasingCurve.Type.InOutQuad)
        
        # When fade out completes, change page and fade in
        def change_page():
            self.content_stack.setCurrentIndex(index)
            next_widget = self.content_stack.currentWidget()
            
            # Fade in animation
            self.fade_in = QPropertyAnimation(next_widget, b"windowOpacity")
            self.fade_in.setDuration(150)
            self.fade_in.setStartValue(0.0)
            self.fade_in.setEndValue(1.0)
            self.fade_in.setEasingCurve(QEasingCurve.Type.InOutQuad)
            self.fade_in.start()
        
        self.fade_animation.finished.connect(change_page)
        self.fade_animation.start()
        """
    
    def apply_styles(self):
        """Apply global styles"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
            }
            QWidget {
                background-color: #1e1e1e;
                color: #FFFFFF;
                font-family: "Segoe UI", Arial, sans-serif;
            }
            QLabel {
                color: #FFFFFF;
            }
            QScrollBar:vertical {
                background-color: #2D2D2D;
                width: 12px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical {
                background-color: #555555;
                border-radius: 6px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #00BFA5;
            }
            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)