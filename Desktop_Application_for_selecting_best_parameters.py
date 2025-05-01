import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QSlider, QPushButton, QFileDialog, QFrame)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QImage, QPixmap
import cv2
import numpy as np


class MammogramProcessor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mammogram Processor")
        self.setGeometry(100, 100, 1200, 600)

        # Main widget and layout
        self.main_widget = QWidget()
        self.setCentralWidget(self.main_widget)
        self.main_layout = QVBoxLayout(self.main_widget)

        # Image display area (horizontal layout)
        self.image_container = QWidget()
        self.image_layout = QHBoxLayout(self.image_container)

        # Original and processed image frames
        self.original_frame = QFrame()
        self.original_frame.setFrameShape(QFrame.StyledPanel)
        self.original_layout = QVBoxLayout(self.original_frame)
        self.original_label = QLabel("Original Image")
        self.original_label.setAlignment(Qt.AlignCenter)
        self.original_layout.addWidget(self.original_label)

        self.processed_frame = QFrame()
        self.processed_frame.setFrameShape(QFrame.StyledPanel)
        self.processed_layout = QVBoxLayout(self.processed_frame)
        self.processed_label = QLabel("Processed Image")
        self.processed_label.setAlignment(Qt.AlignCenter)
        self.processed_layout.addWidget(self.processed_label)

        self.image_layout.addWidget(self.original_frame)
        self.image_layout.addWidget(self.processed_frame)

        # Control panel
        self.control_panel = QWidget()
        self.control_layout = QHBoxLayout(self.control_panel)

        # CLAHE controls
        self.clip_label = QLabel("Clip Limit: 2.0")
        self.clip_slider = QSlider(Qt.Horizontal)
        self.clip_slider.setRange(1, 40)
        self.clip_slider.setValue(20)

        self.grid_label = QLabel("Grid Size: 8")
        self.grid_slider = QSlider(Qt.Horizontal)
        self.grid_slider.setRange(2, 32)
        self.grid_slider.setValue(8)

        # Buttons
        self.load_button = QPushButton("Load Image")
        self.process_button = QPushButton("Apply CLAHE")
        self.he_button = QPushButton("Apply HE")
        self.save_button = QPushButton("Save Processed")

        # Add controls
        self.control_layout.addWidget(self.load_button)
        self.control_layout.addWidget(self.clip_label)
        self.control_layout.addWidget(self.clip_slider)
        self.control_layout.addWidget(self.grid_label)
        self.control_layout.addWidget(self.grid_slider)
        self.control_layout.addWidget(self.process_button)
        self.control_layout.addWidget(self.he_button)
        self.control_layout.addWidget(self.save_button)

        # Main layout
        self.main_layout.addWidget(self.image_container)
        self.main_layout.addWidget(self.control_panel)

        # Initialize
        self.image = None
        self.processed_image = None
        self.clip_limit = 2.0
        self.grid_size = 8

        # Connections
        self.load_button.clicked.connect(self.load_image)
        self.process_button.clicked.connect(self.process_image)
        self.he_button.clicked.connect(self.apply_histogram_equalization)
        self.save_button.clicked.connect(self.save_image)
        self.clip_slider.valueChanged.connect(self.update_clip_limit)
        self.grid_slider.valueChanged.connect(self.update_grid_size)

    def load_image(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self, "Open Image", "", "Image Files (*.png *.jpg *.bmp *.tif)")

        if file_name:
            self.image = cv2.imread(file_name, cv2.IMREAD_GRAYSCALE)
            if self.image is not None:
                self.display_image(self.image, self.original_label)

    def display_image(self, image, label):
        if image.dtype != np.uint8:
            image = cv2.normalize(image, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

        if len(image.shape) == 2:
            image = cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)

        h, w = image.shape[:2]
        max_height = 500
        if h > max_height:
            ratio = max_height / h
            image = cv2.resize(image, (int(w * ratio), int(h * ratio)))

        bytes_per_line = 3 * image.shape[1]
        q_img = QImage(image.data, image.shape[1], image.shape[0],
                       bytes_per_line, QImage.Format_RGB888)
        pixmap = QPixmap.fromImage(q_img)
        label.setPixmap(pixmap)
        label.setText("")

    def update_clip_limit(self, value):
        self.clip_limit = value / 10.0
        self.clip_label.setText(f"Clip Limit: {self.clip_limit:.1f}")

    def update_grid_size(self, value):
        self.grid_size = max(2, value // 2 * 2)
        self.grid_label.setText(f"Grid Size: {self.grid_size}")

    def apply_clahe(self):
        if self.image is not None:
            clahe = cv2.createCLAHE(
                clipLimit=self.clip_limit,
                tileGridSize=(self.grid_size, self.grid_size)
            )
            self.processed_image = clahe.apply(self.image)
            self.display_image(self.processed_image, self.processed_label)

    def process_image(self):
        self.apply_clahe()

    def apply_histogram_equalization(self):
        if self.image is not None:
            self.processed_image = cv2.equalizeHist(self.image)
            self.display_image(self.processed_image, self.processed_label)

    def save_image(self):
        if self.processed_image is not None:
            file_name, _ = QFileDialog.getSaveFileName(
                self, "Save Image", "", "PNG (*.png);;JPEG (*.jpg *.jpeg);;TIFF (*.tif)")

            if file_name:
                # Convert back to uint8 if needed
                if self.processed_image.dtype != np.uint8:
                    to_save = cv2.normalize(self.processed_image, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
                else:
                    to_save = self.processed_image

                cv2.imwrite(file_name, to_save)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MammogramProcessor()
    window.show()
    sys.exit(app.exec_())