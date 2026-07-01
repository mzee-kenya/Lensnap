"""
MainWindow - The primary GUI window for Lensnap.
Now with toolbar, keyboard shortcuts, dark theme, and icon support.
"""

import cv2
import os
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap, QImage, QAction, QKeySequence, QIcon
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QComboBox, QPushButton, QFileDialog, QMessageBox,
    QStatusBar, QToolBar, QMenuBar, QMenu, QSizePolicy  # <-- import QSizePolicy
)

from .camera import CameraThread
from .utils.resource_loader import load_stylesheet, resource_path


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Lensnap")
        self.setMinimumSize(800, 600)
        self.setGeometry(100, 100, 900, 700)

        # Apply dark theme
        self.apply_dark_theme()

        # --- Create UI Components ---
        self.setup_menu_bar()
        self.setup_toolbar()
        self.setup_central_widget()
        self.setup_status_bar()

        # Add icons to buttons (if available)
        self.add_icons()

        # --- Camera Thread ---
        self.camera_thread = CameraThread(camera_index=0)
        self.camera_thread.change_pixmap_signal.connect(self.update_image)
        self.camera_thread.start()

        # --- Signal Connections ---
        self.filter_combo.currentTextChanged.connect(self.on_filter_changed)
        self.snapshot_btn.clicked.connect(self.take_snapshot)
        self.record_btn.toggled.connect(self.on_record_toggled)

        # --- Status Timer ---
        self.status_timer = QTimer()
        self.status_timer.timeout.connect(self.update_status)
        self.status_timer.start(500)

    # ===================== UI Setup Methods =====================

    def apply_dark_theme(self):
        """Load and apply dark theme from resources."""
        stylesheet = load_stylesheet()
        if stylesheet:
            self.setStyleSheet(stylesheet)

    def add_icons(self):
        """Set icons on buttons and actions from resources/icons/."""
        # Snapshot button
        icon_path = resource_path("resources/icons/camera.png")
        if os.path.exists(icon_path):
            self.snapshot_btn.setIcon(QIcon(icon_path))
            self.snapshot_action.setIcon(QIcon(icon_path))

        # Record button
        icon_path = resource_path("resources/icons/record.png")
        if os.path.exists(icon_path):
            self.record_btn.setIcon(QIcon(icon_path))
            self.record_action.setIcon(QIcon(icon_path))

    def setup_menu_bar(self):
        """Create menu bar with File and Help menus."""
        menubar = self.menuBar()

        # File menu
        file_menu = menubar.addMenu("&File")

        self.snapshot_action = QAction("📸 Snapshot", self)
        self.snapshot_action.setShortcut(QKeySequence("Ctrl+S"))
        self.snapshot_action.triggered.connect(self.take_snapshot)
        file_menu.addAction(self.snapshot_action)

        self.record_action = QAction("🔴 Record", self)
        self.record_action.setShortcut(QKeySequence("Ctrl+R"))
        self.record_action.setCheckable(True)
        self.record_action.triggered.connect(self.toggle_recording)
        file_menu.addAction(self.record_action)

        file_menu.addSeparator()

        exit_action = QAction("Exit", self)
        exit_action.setShortcut(QKeySequence("Ctrl+Q"))
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Help menu
        help_menu = menubar.addMenu("&Help")

        about_action = QAction("About Lensnap", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

    def setup_toolbar(self):
        """Create toolbar with quick access buttons."""
        toolbar = QToolBar()
        toolbar.setMovable(False)
        self.addToolBar(toolbar)

        # Snapshot button (we use the same action as menu)
        toolbar.addAction(self.snapshot_action)

        # Record button (we use the same action as menu)
        toolbar.addAction(self.record_action)

        # Spacer to push filter to the right
        spacer = QWidget()
        spacer.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)  # <-- FIXED
        toolbar.addWidget(spacer)

        # Filter selector in toolbar
        toolbar.addWidget(QLabel("Filter:"))
        self.filter_combo = QComboBox()
        self.filter_combo.setMinimumWidth(140)
        self.filter_combo.addItems(CameraThread.get_filter_names())
        toolbar.addWidget(self.filter_combo)

    def setup_central_widget(self):
        """Create central widget with video preview and controls."""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(12)

        # Video preview
        self.video_label = QLabel()
        self.video_label.setObjectName("video_label")
        self.video_label.setAlignment(Qt.AlignCenter)
        self.video_label.setMinimumSize(640, 480)
        self.video_label.setText("📷 No camera feed")
        main_layout.addWidget(self.video_label, stretch=1)

        # Control bar (buttons below video)
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(12)

        self.snapshot_btn = QPushButton("Snapshot")
        self.snapshot_btn.setObjectName("snapshot_btn")
        self.snapshot_btn.setFixedWidth(120)
        controls_layout.addWidget(self.snapshot_btn)

        self.record_btn = QPushButton("Record")
        self.record_btn.setObjectName("record_btn")
        self.record_btn.setFixedWidth(120)
        self.record_btn.setCheckable(True)
        controls_layout.addWidget(self.record_btn)

        controls_layout.addStretch()

        main_layout.addLayout(controls_layout)

    def setup_status_bar(self):
        """Create status bar."""
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")

    # ===================== Camera Methods =====================

    def update_image(self, qt_img: QImage):
        """Display the incoming QImage in the video label."""
        pixmap = QPixmap.fromImage(qt_img)
        scaled_pixmap = pixmap.scaled(
            self.video_label.size(),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        self.video_label.setPixmap(scaled_pixmap)

    def update_status(self):
        """Update status bar with recording state."""
        if self.camera_thread.is_recording():
            self.status_bar.showMessage("🔴 Recording...")
        else:
            self.status_bar.showMessage("Ready")

    def on_filter_changed(self, filter_name: str):
        """Apply filter selection to the camera thread."""
        self.camera_thread.set_filter(filter_name)
        self.status_bar.showMessage(f"Filter: {filter_name}", 2000)

    # ===================== Snapshot =====================

    def take_snapshot(self):
        """Capture and save the current (filtered) frame."""
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Snapshot",
            "",
            "PNG Image (*.png);;JPEG Image (*.jpg *.jpeg)"
        )
        if not file_path:
            return

        frame = self.camera_thread.get_last_frame()
        if frame is not None:
            cv2.imwrite(file_path, frame)
            QMessageBox.information(
                self,
                "Snapshot Saved",
                f"✅ Snapshot saved to:\n{file_path}"
            )
            self.status_bar.showMessage(f"Snapshot saved: {file_path}", 3000)
        else:
            QMessageBox.warning(
                self,
                "No Frame",
                "No frame captured yet. Please check the camera."
            )

    # ===================== Recording =====================

    def toggle_recording(self):
        """Toggle recording state (called from toolbar or shortcut)."""
        self.record_btn.toggle()
        self.record_action.setChecked(self.record_btn.isChecked())

    def on_record_toggled(self, checked: bool):
        """Handle record button toggle: start/stop recording."""
        if checked:
            file_path, _ = QFileDialog.getSaveFileName(
                self,
                "Save Video",
                "",
                "AVI Video (*.avi);;MP4 Video (*.mp4)"
            )
            if not file_path:
                self.record_btn.setChecked(False)
                self.record_action.setChecked(False)
                return

            self.camera_thread.start_recording(file_path)
            self.record_btn.setText("⏹ Stop")
            self.record_action.setText("⏹ Stop")
            self.status_bar.showMessage(f"Recording to {file_path}", 3000)
        else:
            self.camera_thread.stop_recording()
            self.record_btn.setText("🔴 Record")
            self.record_action.setText("🔴 Record")
            self.status_bar.showMessage("Recording stopped", 2000)

    # ===================== About Dialog =====================

    def show_about(self):
        """Show about dialog."""
        QMessageBox.about(
            self,
            "About Lensnap",
            """
            <h1>📷 Lensnap</h1>
            <p><b>Version:</b> 1.0.0</p>
            <p>A modern camera & video desktop application with real-time filters.</p>
            <br>
            <p><b>Features:</b></p>
            <ul>
                <li>Live webcam preview</li>
                <li>10+ real-time filters</li>
                <li>Snapshot capture</li>
                <li>Video recording</li>
                <li>Keyboard shortcuts</li>
            </ul>
            <br>
            <p>Built with PySide6 &amp; OpenCV</p>
            <p style="color: #888;">© 2026 Lensnap</p>
            """
        )

    # ===================== Cleanup =====================

    def closeEvent(self, event):
        """Stop the camera thread when window closes."""
        self.camera_thread.stop()
        event.accept()