"""
Activity Tracker Page - Perfect Scrollable Version
Clean, professional, and fully scrollable
"""
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QTableWidget, QTableWidgetItem, 
                             QHeaderView, QFrame, QScrollArea, QDialog, 
                             QFormLayout, QLineEdit, QComboBox, QSpinBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

class LogActivityDialog(QDialog):
    """Dialog untuk menambah aktivitas baru"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Log New Activity")
        self.setFixedWidth(450)
        self.init_ui()

    def init_ui(self):
        self.setStyleSheet("background-color: #2d2d2d; color: #FFFFFF;")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)
        
        header = QLabel("📝 Add Activity Details")
        header.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
        header.setStyleSheet("color: #FFFFFF; margin-bottom: 10px;")
        layout.addWidget(header)

        form = QFormLayout()
        form.setSpacing(18)
        form.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        
        self.type_input = QComboBox()
        self.type_input.addItems(["Running", "Cycling", "Gym", "Walking", "Swimming", "Yoga", "Other"])
        
        self.duration_input = QSpinBox()
        self.duration_input.setRange(1, 500)
        self.duration_input.setSuffix(" min")
        self.duration_input.setValue(30)
        
        self.dist_input = QLineEdit()
        self.dist_input.setPlaceholderText("e.g. 5.0")
        
        self.calories_input = QSpinBox()
        self.calories_input.setRange(1, 3000)
        self.calories_input.setSuffix(" kcal")
        self.calories_input.setValue(200)
        
        self.hr_input = QSpinBox()
        self.hr_input.setRange(0, 220)
        self.hr_input.setSuffix(" bpm")
        self.hr_input.setValue(0)
        
        self.note_input = QLineEdit()
        self.note_input.setPlaceholderText("How was your session?")
        
        # Dark theme input style
        input_style = """
            padding: 12px 15px; 
            border: 2px solid #555555; 
            border-radius: 8px; 
            background: #3d3d3d;
            color: #FFFFFF;
            font-size: 13px;
        """
        focus_style = """
            QLineEdit:focus, QComboBox:focus, QSpinBox:focus {
                border: 2px solid #00BFA5;
            }
        """
        
        for w in [self.type_input, self.duration_input, self.dist_input, 
                  self.calories_input, self.hr_input, self.note_input]:
            w.setStyleSheet(input_style + focus_style)

        form.addRow("Activity Type:", self.type_input)
        form.addRow("Duration:", self.duration_input)
        form.addRow("Distance (km):", self.dist_input)
        form.addRow("Calories:", self.calories_input)
        form.addRow("Heart Rate:", self.hr_input)
        form.addRow("Notes:", self.note_input)
        
        layout.addLayout(form)
        layout.addSpacing(25)
        
        # Buttons
        btn_layout = QHBoxLayout()
        
        btn_cancel = QPushButton("Cancel")
        btn_cancel.setFixedHeight(45)
        btn_cancel.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_cancel.setStyleSheet("""
            QPushButton {
                background: #3d3d3d;
                color: #CCCCCC;
                padding: 12px 30px;
                border-radius: 8px;
                font-weight: bold;
                border: 2px solid #555555;
                font-size: 14px;
            }
            QPushButton:hover { 
                background: #454545; 
                border: 2px solid #666666;
            }
        """)
        btn_cancel.clicked.connect(self.reject)
        
        btn_save = QPushButton("💾 Save Activity")
        btn_save.setFixedHeight(45)
        btn_save.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_save.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, 
                    stop:0 #00BFA5, stop:1 #00D4B8);
                color: white; 
                padding: 12px 30px; 
                border-radius: 8px; 
                font-weight: bold; 
                border: none;
                font-size: 14px;
            }
            QPushButton:hover { background: #00D4B8; }
        """)
        btn_save.clicked.connect(self.accept)
        
        btn_layout.addWidget(btn_cancel)
        btn_layout.addWidget(btn_save)
        layout.addLayout(btn_layout)

class ActivityPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()

    def init_ui(self):
        # Main layout without margins
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Scroll Area Setup
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll.setStyleSheet("""
            QScrollArea {
                background-color: #1e1e1e;
                border: none;
            }
            QScrollBar:vertical {
                background-color: #2D2D2D;
                width: 12px;
                border-radius: 6px;
                margin: 0px;
            }
            QScrollBar::handle:vertical {
                background-color: #555555;
                border-radius: 6px;
                min-height: 30px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #00BFA5;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        
        # Content Container
        container = QWidget()
        container.setStyleSheet("background-color: #1e1e1e;")
        content_layout = QVBoxLayout(container)
        content_layout.setContentsMargins(30, 30, 30, 30)
        content_layout.setSpacing(25)

        # 1. HEADER
        header = self.create_header()
        content_layout.addWidget(header)

        # 2. STATS CARDS
        stats = self.create_stats_section()
        content_layout.addWidget(stats)

        # 3. CHARTS SECTION
        charts = self.create_charts_section()
        content_layout.addWidget(charts)

        # 4. ACTIVITY TABLE
        table = self.create_table_section()
        content_layout.addWidget(table)

        # 5. WEEKLY SUMMARY
        summary = self.create_summary_section()
        content_layout.addWidget(summary)

        # Add stretch at end to push content up
        content_layout.addStretch()

        scroll.setWidget(container)
        main_layout.addWidget(scroll)

    def create_header(self):
        """Create header section"""
        header = QFrame()
        header.setFixedHeight(110)
        header.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, 
                    stop:0 #00BFA5, stop:1 #00D4B8);
                border-radius: 20px;
            }
        """)
        
        layout = QHBoxLayout(header)
        layout.setContentsMargins(30, 0, 30, 0)
        
        # Title section
        title_layout = QVBoxLayout()
        title_layout.setSpacing(5)
        
        title = QLabel("🏃 Activity Tracker")
        title.setFont(QFont("Segoe UI", 28, QFont.Weight.Bold))
        title.setStyleSheet("color: white; background: transparent;")
        
        subtitle = QLabel("Track your movement, calories, and fitness progress")
        subtitle.setFont(QFont("Segoe UI", 13))
        subtitle.setStyleSheet("color: rgba(255,255,255,0.9); background: transparent;")
        
        title_layout.addStretch()
        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)
        title_layout.addStretch()
        
        # Button
        btn_log = QPushButton("+ Log Activity")
        btn_log.setFixedSize(160, 48)
        btn_log.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_log.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        btn_log.setStyleSheet("""
            QPushButton {
                background: white; 
                color: #00BFA5; 
                border-radius: 12px; 
                border: none;
            }
            QPushButton:hover { background: #f0f0f0; }
        """)
        btn_log.clicked.connect(self.open_log_dialog)
        
        layout.addLayout(title_layout)
        layout.addStretch()
        layout.addWidget(btn_log)
        
        return header

    def create_stats_section(self):
        """Create stats cards section"""
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setSpacing(20)
        
        stats = [
            ("🔥", "Total Burned", "1,240", "kcal", "#ef4444"),
            ("⏱️", "Active Time", "85", "min", "#10b981"),
            ("🏃", "Distance", "12.4", "km", "#3b82f6"),
            ("⚡", "Streak", "12", "days", "#f59e0b")
        ]
        
        for icon, title, value, unit, color in stats:
            card = self.create_stat_card(icon, title, value, unit, color)
            layout.addWidget(card)
        
        return container

    def create_stat_card(self, icon, title, value, unit, color):
        """Create individual stat card"""
        card = QFrame()
        card.setFixedHeight(140)
        card.setStyleSheet(f"""
            QFrame {{
                background: #2d2d2d; 
                border-radius: 16px; 
                border: 2px solid #3d3d3d;
            }}
            QFrame:hover {{
                border: 2px solid {color};
                background: #333333;
            }}
        """)
        
        layout = QVBoxLayout(card)
        layout.setContentsMargins(22, 22, 22, 22)
        layout.setSpacing(10)
        
        # Header
        header_layout = QHBoxLayout()
        
        title_label = QLabel(title)
        title_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        title_label.setStyleSheet("color: #AAAAAA; background: transparent;")
        
        icon_label = QLabel(icon)
        icon_label.setFont(QFont("Segoe UI", 24))
        icon_label.setStyleSheet("background: transparent;")
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(icon_label)
        
        # Value
        value_layout = QHBoxLayout()
        value_layout.setSpacing(8)
        
        value_label = QLabel(value)
        value_label.setFont(QFont("Segoe UI", 32, QFont.Weight.Bold))
        value_label.setStyleSheet(f"color: {color}; background: transparent;")
        
        unit_label = QLabel(unit)
        unit_label.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        unit_label.setStyleSheet("color: #888888; background: transparent; margin-top: 10px;")
        
        value_layout.addWidget(value_label)
        value_layout.addWidget(unit_label)
        value_layout.addStretch()
        
        layout.addLayout(header_layout)
        layout.addStretch()
        layout.addLayout(value_layout)
        
        return card

    def create_charts_section(self):
        """Create charts placeholder section"""
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setSpacing(20)
        
        # Chart 1
        chart1 = QFrame()
        chart1.setFixedHeight(320)
        chart1.setStyleSheet("""
            QFrame {
                background: #2d2d2d;
                border-radius: 16px;
                border: 2px solid #3d3d3d;
            }
        """)
        
        chart1_layout = QVBoxLayout(chart1)
        chart1_layout.setContentsMargins(25, 25, 25, 25)
        
        title1 = QLabel("📊 Activity Distribution")
        title1.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title1.setStyleSheet("color: #FFFFFF; background: transparent;")
        
        placeholder1 = QLabel("Chart Coming Soon\n\nPie chart showing\nactivity type distribution")
        placeholder1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        placeholder1.setFont(QFont("Segoe UI", 13))
        placeholder1.setStyleSheet("color: #888888; background: transparent; margin-top: 30px;")
        
        chart1_layout.addWidget(title1)
        chart1_layout.addWidget(placeholder1)
        chart1_layout.addStretch()
        
        # Chart 2
        chart2 = QFrame()
        chart2.setFixedHeight(320)
        chart2.setStyleSheet("""
            QFrame {
                background: #2d2d2d;
                border-radius: 16px;
                border: 2px solid #3d3d3d;
            }
        """)
        
        chart2_layout = QVBoxLayout(chart2)
        chart2_layout.setContentsMargins(25, 25, 25, 25)
        
        title2 = QLabel("📈 Weekly Performance")
        title2.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title2.setStyleSheet("color: #FFFFFF; background: transparent;")
        
        placeholder2 = QLabel("Chart Coming Soon\n\nBar chart showing\nweekly activity progress")
        placeholder2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        placeholder2.setFont(QFont("Segoe UI", 13))
        placeholder2.setStyleSheet("color: #888888; background: transparent; margin-top: 30px;")
        
        chart2_layout.addWidget(title2)
        chart2_layout.addWidget(placeholder2)
        chart2_layout.addStretch()
        
        layout.addWidget(chart1)
        layout.addWidget(chart2)
        
        return container

    def create_table_section(self):
        """Create activity history table"""
        container = QFrame()
        container.setStyleSheet("""
            QFrame {
                background: #2d2d2d;
                border-radius: 16px;
                border: 2px solid #3d3d3d;
            }
        """)
        
        layout = QVBoxLayout(container)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(15)
        
        title = QLabel("📋 Recent Activity History")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #FFFFFF; background: transparent;")
        layout.addWidget(title)
        
        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(["TIME", "ACTIVITY", "DURATION", "DISTANCE", "CALORIES", "HR"])
        self.table.verticalHeader().setVisible(False)
        self.table.setShowGrid(False)
        self.table.setMinimumHeight(400)
        self.table.setStyleSheet("""
            QTableWidget { 
                background: #2d2d2d; 
                border: none; 
                color: #CCCCCC; 
                font-size: 13px;
            }
            QHeaderView::section { 
                background: #252525; 
                color: #FFFFFF; 
                padding: 14px; 
                border: none; 
                font-weight: bold; 
                font-size: 12px;
                border-bottom: 2px solid #3d3d3d;
            }
            QTableWidget::item { 
                border-bottom: 1px solid #3d3d3d; 
                padding: 16px; 
            }
            QTableWidget::item:selected { 
                background-color: rgba(0, 191, 165, 0.2); 
                color: #FFFFFF; 
            }
            QTableWidget::item:hover {
                background-color: #333333;
            }
        """)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        layout.addWidget(self.table)
        
        # Add sample data
        sample_data = [
            ("08:30", "Running", "45 min", "5.2 km", "450 kcal", "145 bpm"),
            ("12:15", "Walking", "20 min", "1.8 km", "95 kcal", "98 bpm"),
            ("17:00", "Gym", "60 min", "-", "320 kcal", "128 bpm"),
            ("19:15", "Cycling", "30 min", "8.5 km", "280 kcal", "132 bpm"),
            ("06:00", "Yoga", "40 min", "-", "120 kcal", "85 bpm"),
            ("20:30", "Swimming", "35 min", "1.2 km", "310 kcal", "118 bpm"),
        ]
        
        for time, activity, duration, distance, calories, hr in sample_data:
            self.add_table_row(time, activity, duration, distance, calories, hr)
        
        return container

    def create_summary_section(self):
        """Create weekly summary"""
        container = QFrame()
        container.setFixedHeight(180)
        container.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #667eea, stop:1 #764ba2);
                border-radius: 16px;
            }
        """)
        
        layout = QVBoxLayout(container)
        layout.setContentsMargins(30, 30, 30, 30)
        
        title = QLabel("🎯 This Week's Summary")
        title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        title.setStyleSheet("color: white; background: transparent;")
        
        stats_text = QLabel("✓ 6 workouts completed\n✓ 4.5 hours active time\n✓ 2,450 calories burned\n✓ 32.5 km distance covered")
        stats_text.setFont(QFont("Segoe UI", 14))
        stats_text.setStyleSheet("color: rgba(255, 255, 255, 0.95); background: transparent; line-height: 1.8;")
        
        layout.addWidget(title)
        layout.addSpacing(15)
        layout.addWidget(stats_text)
        layout.addStretch()
        
        return container

    def add_table_row(self, time, activity, duration, distance, calories, hr):
        """Add row to activity table"""
        row = self.table.rowCount()
        self.table.insertRow(row)
        
        items = [time, activity, duration, distance, calories, hr]
        for col, value in enumerate(items):
            item = QTableWidgetItem(value)
            item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            self.table.setItem(row, col, item)

    def open_log_dialog(self):
        """Open activity logging dialog"""
        dialog = LogActivityDialog(self)
        if dialog.exec():
            from datetime import datetime
            now = datetime.now().strftime("%H:%M")
            
            act_type = dialog.type_input.currentText()
            dur = f"{dialog.duration_input.value()} min"
            dist = f"{dialog.dist_input.text()} km" if dialog.dist_input.text() else "-"
            cal = f"{dialog.calories_input.value()} kcal"
            hr = f"{dialog.hr_input.value()} bpm" if dialog.hr_input.value() > 0 else "-"
            
            # Insert to top of table
            self.table.insertRow(0)
            items = [now, act_type, dur, dist, cal, hr]
            for col, value in enumerate(items):
                item = QTableWidgetItem(value)
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(0, col, item)