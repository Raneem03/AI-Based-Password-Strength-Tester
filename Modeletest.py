# password_strength_app_pro.py

import sys
import joblib
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QLabel, QLineEdit, QProgressBar,
    QFrame
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from zxcvbn import zxcvbn


class PasswordStrengthApp(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("AI-Based Password Strength Tester")
        self.setGeometry(300, 150, 800, 500)

        # Load ML model
        self.model = joblib.load("password_model.pkl")

        # Load RockYou sample
        self.rockyou_set = self.load_rockyou("rockyou_sample.txt")

        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setSpacing(25)
        main_layout.setContentsMargins(60, 40, 60, 40)

        # Title
        title = QLabel("AI-Based Password Strength Analyzer")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 22, QFont.Bold))
        title.setStyleSheet("color: white;")
        main_layout.addWidget(title)

        subtitle = QLabel("Real-Time ML + Entropy + Breach Detection")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setFont(QFont("Arial", 12))
        subtitle.setStyleSheet("color: #dddddd;")
        main_layout.addWidget(subtitle)

        # Divider
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("color: white;")
        main_layout.addWidget(line)

        # Password Label
        self.label = QLabel("Enter Password")
        self.label.setFont(QFont("Arial", 14))
        self.label.setStyleSheet("color: white;")
        main_layout.addWidget(self.label)

        # Password Input
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setFont(QFont("Arial", 14))
        self.password_input.setFixedHeight(45)
        self.password_input.setStyleSheet("""
            QLineEdit {
                background-color: white;
                border-radius: 10px;
                padding-left: 15px;
                border: 2px solid #cccccc;
            }
            QLineEdit:focus {
                border: 2px solid #4CAF50;
            }
        """)
        self.password_input.textChanged.connect(self.evaluate_password)
        main_layout.addWidget(self.password_input)

        # Strength Label
        self.strength_label = QLabel("Strength: ")
        self.strength_label.setFont(QFont("Arial", 16, QFont.Bold))
        self.strength_label.setAlignment(Qt.AlignCenter)
        self.strength_label.setStyleSheet("color: white;")
        main_layout.addWidget(self.strength_label)

        # Progress Bar
        self.progress = QProgressBar()
        self.progress.setFixedHeight(30)
        self.progress.setRange(0, 100)
        self.progress.setTextVisible(False)
        self.progress.setStyleSheet(self.progress_style("#cccccc"))
        main_layout.addWidget(self.progress)

        self.setLayout(main_layout)

        # Background Gradient
        self.setStyleSheet("""
            QWidget {
                background: qlineargradient(
                    spread:pad,
                    x1:0, y1:0, x2:1, y2:1,
                    stop:0 #1f4037,
                    stop:1 #99f2c8
                );
            }
        """)

    def progress_style(self, color):
        return f"""
        QProgressBar {{
            background-color: #eeeeee;
            border-radius: 15px;
        }}
        QProgressBar::chunk {{
            background-color: {color};
            border-radius: 15px;
        }}
        """

    def load_rockyou(self, path):
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                return set(line.strip() for line in f)
        except:
            return set()

    def evaluate_password(self):
        password = self.password_input.text()

        if not password:
            self.progress.setValue(0)
            self.strength_label.setText("Strength:")
            return

        # zxcvbn entropy
        zx = zxcvbn(password)
        zx_score = zx['score']
        entropy_score = (zx_score / 4) * 50

        # ML prediction
        ml_prediction = self.model.predict([password])[0]
        ml_score = 50 if ml_prediction == 1 else 10

        # RockYou check
        if password in self.rockyou_set:
            final_score = 5
            strength_text = "Very Weak (Compromised Password)"
            color = "#d32f2f"
        else:
            final_score = int(entropy_score + ml_score)

            if final_score < 40:
                strength_text = "Weak"
                color = "#e53935"
            elif final_score < 75:
                strength_text = "Moderate"
                color = "#fbc02d"
            else:
                strength_text = "Strong"
                color = "#43a047"

        self.progress.setValue(min(final_score, 100))
        self.progress.setStyleSheet(self.progress_style(color))
        self.strength_label.setText(f"Strength: {strength_text}")
        self.strength_label.setStyleSheet(f"color: {color};")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PasswordStrengthApp()
    window.show()
    sys.exit(app.exec_())