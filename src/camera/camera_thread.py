"""
CameraThread - Background worker for webcam capture, filtering, and recording.
Supports filters that change frame size (like frame borders).
"""

import cv2
import numpy as np
from PySide6.QtCore import QThread, Signal, QMutex, QMutexLocker
from PySide6.QtGui import QImage

# Import filter registry from the filters package
from ..filters import create_filter_instances


class CameraThread(QThread):
    change_pixmap_signal = Signal(QImage)

    def __init__(self, camera_index: int = 0):
        super().__init__()

        self.camera_index = camera_index
        self.cap = None
        self._run_flag = True

        # Filter management
        self.filter_instances = create_filter_instances()
        self.current_filter_name = "None"

        # Recording state
        self._recording = False
        self.video_writer = None
        self._fps = 20.0
        self._record_mutex = QMutex()

        # Fixed recording dimensions (set when recording starts)
        self.recording_width = 640
        self.recording_height = 480

        # Original camera size (used as fallback)
        self.frame_width = 640
        self.frame_height = 480

        # Store last processed frame for snapshots
        self.last_frame = None
        self._frame_mutex = QMutex()

    def run(self):
        self.cap = cv2.VideoCapture(self.camera_index)
        if not self.cap.isOpened():
            print(f"Error: Could not open camera {self.camera_index}")
            self._run_flag = False
            return

        # Set resolution (optional)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.frame_width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.frame_height)

        # Get actual camera size
        self.frame_width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.frame_height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        while self._run_flag:
            ret, frame = self.cap.read()
            if not ret:
                break

            # Apply filter
            processed = self.apply_filter(frame)

            # Store for snapshots (thread‑safe)
            with QMutexLocker(self._frame_mutex):
                self.last_frame = processed.copy()

            # Emit for display
            self.emit_frame(processed)

            # --- Recording: write the frame (resize if needed) ---
            if self._recording and self.video_writer is not None:
                # If processed size differs from writer size, resize to match
                h, w = processed.shape[:2]
                if w != self.recording_width or h != self.recording_height:
                    processed = cv2.resize(processed, (self.recording_width, self.recording_height))
                self.video_writer.write(processed)

        self.release_camera()
        self.stop_recording()

    def apply_filter(self, frame: np.ndarray) -> np.ndarray:
        if self.current_filter_name == "None":
            return frame
        filter_obj = self.filter_instances.get(self.current_filter_name)
        if filter_obj is not None:
            return filter_obj.apply(frame)
        return frame

    def emit_frame(self, frame: np.ndarray):
        h, w, ch = frame.shape
        bytes_per_line = ch * w
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        qt_img = QImage(rgb_frame.data, w, h, bytes_per_line, QImage.Format_RGB888)
        self.change_pixmap_signal.emit(qt_img)

    def set_filter(self, filter_name: str):
        if filter_name in self.filter_instances or filter_name == "None":
            self.current_filter_name = filter_name
        else:
            print(f"Warning: Filter '{filter_name}' not found.")

    def start_recording(self, file_path: str):
        with QMutexLocker(self._record_mutex):
            if self._recording:
                return

            # Get current processed frame to determine size
            with QMutexLocker(self._frame_mutex):
                if self.last_frame is not None:
                    h, w = self.last_frame.shape[:2]
                    self.recording_width = w
                    self.recording_height = h
                else:
                    # Fallback to camera size
                    self.recording_width = self.frame_width
                    self.recording_height = self.frame_height

            # Determine codec
            if file_path.lower().endswith('.mp4'):
                fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            else:
                fourcc = cv2.VideoWriter_fourcc(*'XVID')

            self.video_writer = cv2.VideoWriter(
                file_path,
                fourcc,
                self._fps,
                (self.recording_width, self.recording_height)
            )

            if self.video_writer.isOpened():
                self._recording = True
            else:
                print(f"Error: Could not open video writer for {file_path}")
                self.video_writer = None

    def stop_recording(self):
        with QMutexLocker(self._record_mutex):
            self._recording = False
            if self.video_writer is not None:
                self.video_writer.release()
                self.video_writer = None

    def is_recording(self) -> bool:
        with QMutexLocker(self._record_mutex):
            return self._recording

    def get_last_frame(self) -> np.ndarray:
        with QMutexLocker(self._frame_mutex):
            if self.last_frame is not None:
                return self.last_frame.copy()
            return None

    def release_camera(self):
        if self.cap is not None:
            self.cap.release()
            self.cap = None

    def stop(self):
        self._run_flag = False
        self.wait()
        self.release_camera()
        self.stop_recording()

    @staticmethod
    def get_filter_names():
        instances = create_filter_instances()
        return ["None"] + list(instances.keys())