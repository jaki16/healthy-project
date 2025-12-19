"""
Splash Screen with Loading Animation
File: src/ui/windows/splash_screen.py
"""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QProgressBar
from PyQt6.QtCore import Qt, QTimer, pyqtSignal, QPropertyAnimation, QEasingCurve
from PyQt6.QtGui import QFont, QPixmap, QPalette, QColor


class SplashScreen(QWidget):
    """Animated splash screen with loading progress"""
    
    finished = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.progress = 0
        self.setup_ui()
        self.start_loading()
        
    def setup_ui(self):
        """Setup splash screen UI"""
        # Window settings
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFixedSize(600, 400)
        
        # Center on screen
        screen = self.screen().geometry()
        x = (screen.width() - self.width()) // 2
        y = (screen.height() - self.height()) // 2
        self.move(x, y)
        
        # Main container
        container = QWidget(self)
        container.setGeometry(0, 0, 600, 400)
        container.setStyleSheet("""
            QWidget {
                background-color: #1E1E1E;
                border-radius: 20px;
                border: 2px solid #00BFA5;
            }
        """)
        
        # Layout
        layout = QVBoxLayout(container)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Logo/Icon (using emoji for now)
        logo = QLabel("❤️⚡")
        logo.setFont(QFont("Segoe UI Emoji", 64))
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo.setStyleSheet("border: none; background: transparent;")
        layout.addWidget(logo)
        
        # App name
        app_name = QLabel("HealthTrack NagaHitam")
        app_name.setFont(QFont("Segoe UI", 32, QFont.Weight.Bold))
        app_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        app_name.setStyleSheet("""
            color: #00BFA5;
            border: none;
            background: transparent;
        """)
        layout.addWidget(app_name)
        
        # Subtitle
        subtitle = QLabel("Pro")
        subtitle.setFont(QFont("Segoe UI", 16))
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("""
            color: #888888;
            border: none;
            background: transparent;
        """)
        layout.addWidget(subtitle)
        
        layout.addSpacing(20)
        
        # Loading message
        self.loading_label = QLabel("Initializing...")
        self.loading_label.setFont(QFont("Segoe UI", 11))
        self.loading_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.loading_label.setStyleSheet("""
            color: #CCCCCC;
            border: none;
            background: transparent;
        """)
        layout.addWidget(self.loading_label)
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setFixedHeight(6)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                background-color: #2D2D2D;
                border-radius: 3px;
                border: none;
            }
            QProgressBar::chunk {
                background-color: qlineargradient(
                    x1:0, y1:0, x2:1, y2:0,
                    stop:0 #00BFA5,
                    stop:1 #00E5CC
                );
                border-radius: 3px;
            }
        """)
        layout.addWidget(self.progress_bar)
        
        # Version
        version = QLabel("Version 1.0.0")
        version.setFont(QFont("Segoe UI", 9))
        version.setAlignment(Qt.AlignmentFlag.AlignCenter)
        version.setStyleSheet("""
            color: #666666;
            border: none;
            background: transparent;
            margin-top: 10px;
        """)
        layout.addWidget(version)
        
        # Fade in animation
        self.fade_in()
    
    def fade_in(self):
        """Fade in animation"""
        self.setWindowOpacity(0.0)
        
        self.animation = QPropertyAnimation(self, b"windowOpacity")
        self.animation.setDuration(500)
        self.animation.setStartValue(0.0)
        self.animation.setEndValue(1.0)
        self.animation.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self.animation.start()
    
    def start_loading(self):
        """Start loading simulation"""
        self.loading_messages = [
            "Initializing application...",
            "Loading UI components...",
            "Setting up database...",
            "Connecting services...",
            "Loading AI models...",
            "Preparing dashboard...",
            "Almost ready...",
            "Starting application..."
        ]
        self.message_index = 0
        
        # Progress timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_progress)
        self.timer.start(200)  # Update every 200ms
    
    def update_progress(self):
        """Update loading progress"""
        self.progress += 5
        
        if self.progress > 100:
            self.progress = 100
            self.timer.stop()
            self.fade_out()
            return
        
        self.progress_bar.setValue(self.progress)
        
        # Update loading message
        msg_progress = int((self.progress / 100) * len(self.loading_messages))
        if msg_progress < len(self.loading_messages):
            self.loading_label.setText(self.loading_messages[msg_progress])
    
    def fade_out(self):
        """Fade out and close"""
        QTimer.singleShot(300, lambda: self.fade_out_animation())
    
    def fade_out_animation(self):
        """Fade out animation"""
        self.fade_animation = QPropertyAnimation(self, b"windowOpacity")
        self.fade_animation.setDuration(500)
        self.fade_animation.setStartValue(1.0)
        self.fade_animation.setEndValue(0.0)
        self.fade_animation.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self.fade_animation.finished.connect(self.on_finished)
        self.fade_animation.start()
    
    def on_finished(self):
        """Emit finished signal"""
        self.finished.emit()