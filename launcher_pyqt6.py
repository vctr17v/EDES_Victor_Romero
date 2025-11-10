"""
Launcher con PyQt6 - Transparencia Real y Escalado Perfecto
=========================================================
Instalar: pip install PyQt6 opencv-python pillow pygame
"""

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, 
                             QHBoxLayout, QWidget, QPushButton, QLineEdit, 
                             QLabel, QSlider, QMessageBox, QProgressBar,
                             QSystemTrayIcon, QMenu, QGraphicsDropShadowEffect)
from PyQt6.QtCore import Qt, QTimer, QThread, pyqtSignal, QPropertyAnimation, QEasingCurve, QRect
from PyQt6.QtGui import QPixmap, QFont, QPalette, QColor, QMovie, QImage, QIcon
import cv2
import numpy as np
from PIL import Image
import pygame
import time

class VideoWidget(QLabel):
    def __init__(self):
        super().__init__()
        self.setScaledContents(True)
        self.setStyleSheet("background: transparent;")
        
        # Inicializar video
        try:
            self.cap = cv2.VideoCapture("naruto.mp4")
            self.timer = QTimer()
            self.timer.timeout.connect(self.update_frame)
            self.timer.start(33)  # ~30 FPS
        except:
            self.setText("🌌 VIDEO NO DISPONIBLE 🌌")
            self.setAlignment(Qt.AlignmentFlag.AlignCenter)
    
    def update_frame(self):
        try:
            ret, frame = self.cap.read()
            if not ret:
                self.cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                ret, frame = self.cap.read()
            
            if ret:
                # Redimensionar al tamaño del widget
                height, width, channel = frame.shape
                widget_size = self.size()
                frame = cv2.resize(frame, (widget_size.width(), widget_size.height()))
                
                # Convertir a QPixmap
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                h, w, ch = frame.shape
                bytes_per_line = ch * w
                qt_image = QPixmap.fromImage(
                    QImage(frame.data, w, h, bytes_per_line, QImage.Format.Format_RGB888)
                )
                self.setPixmap(qt_image)
        except Exception as e:
            print(f"Error en video: {e}")

class LauncherQt(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_audio()
        self.init_ui()
        self.setup_animations()
        self.setup_system_tray()
        
    def init_audio(self):
        try:
            pygame.mixer.init()
            pygame.mixer.music.load("cancion.mp3")
            pygame.mixer.music.play(-1)
            self.audio_ok = True
            # Sonido de click
            try:
                self.click_sound = pygame.mixer.Sound("click.mp3")
            except:
                self.click_sound = None
        except:
            self.audio_ok = False
            self.click_sound = None
    
    def init_ui(self):
        self.setWindowTitle("🎮 Launcher PyQt6 - Professional Edition")
        self.setGeometry(100, 100, 1200, 800)
        self.setMinimumSize(800, 600)
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Video de fondo
        self.video_widget = VideoWidget()
        self.video_widget.setParent(central_widget)
        self.video_widget.setGeometry(0, 0, 1200, 800)
        
        # Panel principal con efectos profesionales
        self.main_panel = QWidget(central_widget)
        self.main_panel.setFixedSize(650, 550)  # Ligeramente más grande
        
        # Efecto de sombra profesional
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setXOffset(10)
        shadow.setYOffset(10)
        shadow.setColor(QColor(0, 0, 0, 150))
        self.main_panel.setGraphicsEffect(shadow)
        
        # Estilo profesional mejorado
        self.main_panel.setStyleSheet("""
            QWidget#main_panel {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(40, 40, 40, 200),
                    stop:0.5 rgba(30, 30, 30, 180),
                    stop:1 rgba(20, 20, 20, 160));
                border-radius: 25px;
                border: 2px solid qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 cyan, stop:0.5 #00BFFF, stop:1 cyan);
            }
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(70, 130, 200, 220),
                    stop:1 rgba(30, 90, 160, 200));
                color: white;
                border: none;
                border-radius: 15px;
                font-size: 16px;
                font-weight: bold;
                padding: 15px;
                margin: 5px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(100, 160, 230, 240),
                    stop:1 rgba(60, 120, 190, 220));
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(40, 100, 170, 200),
                    stop:1 rgba(20, 70, 140, 180));
            }
            QLineEdit {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(255, 255, 255, 230),
                    stop:1 rgba(240, 240, 240, 200));
                border: 2px solid #4CAF50;
                border-radius: 15px;
                padding: 12px;
                font-size: 16px;
                margin: 5px;
            }
            QLineEdit:focus {
                border: 2px solid cyan;
                background: rgba(255, 255, 255, 250);
            }
            QLabel {
                color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 cyan, stop:0.5 white, stop:1 cyan);
                font-weight: bold;
                margin: 5px;
            }
            QSlider::groove:horizontal {
                border: 2px solid #4CAF50;
                height: 8px;
                background: rgba(255, 255, 255, 100);
                border-radius: 4px;
            }
            QSlider::handle:horizontal {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 cyan, stop:1 #00BFFF);
                border: 2px solid white;
                width: 18px;
                margin: -5px 0;
                border-radius: 9px;
            }
        """)
        self.main_panel.setObjectName("main_panel")
        
        # Centrar el panel inicialmente
        self.center_panel()
        
        # Layout del panel
        panel_layout = QVBoxLayout(self.main_panel)
        panel_layout.setContentsMargins(25, 25, 25, 25)
        panel_layout.setSpacing(12)
        
        # Título con gradiente
        title = QLabel("� LAUNCHER PROFESIONAL �")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setFont(QFont("Arial", 26, QFont.Weight.Bold))
        panel_layout.addWidget(title)
        
        # Barra de carga (animación de inicio)
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid cyan;
                border-radius: 10px;
                text-align: center;
                background: rgba(255, 255, 255, 50);
            }
            QProgressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 cyan, stop:1 #00BFFF);
                border-radius: 8px;
            }
        """)
        panel_layout.addWidget(self.progress_bar)
        
        # Campo de entrada mejorado
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("✨ Introduce un número mágico...")
        self.input_field.returnPressed.connect(self.on_enter_pressed)  # Enter para ejecutar
        panel_layout.addWidget(self.input_field)
        
        # Botones principales con iconos
        btn_temp = QPushButton("🌡️ Conversión de Temperatura")
        btn_temp.clicked.connect(lambda: self.execute_with_animation(self.convert_temperature))
        panel_layout.addWidget(btn_temp)
        
        btn_table = QPushButton("📊 Tabla de Multiplicar")
        btn_table.clicked.connect(lambda: self.execute_with_animation(self.show_table))
        panel_layout.addWidget(btn_table)
        
        # Controles adicionales en grid
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(12)
        
        btn_music = QPushButton("🎵")
        btn_music.setFixedSize(60, 50)
        btn_music.setToolTip("Pausar/Reanudar Música")
        btn_music.clicked.connect(self.toggle_music)
        controls_layout.addWidget(btn_music)
        
        btn_transparency = QPushButton("👁️")
        btn_transparency.setFixedSize(60, 50)
        btn_transparency.setToolTip("Cambiar Transparencia")
        btn_transparency.clicked.connect(self.change_transparency)
        controls_layout.addWidget(btn_transparency)
        
        btn_fullscreen = QPushButton("🖥️")
        btn_fullscreen.setFixedSize(60, 50)
        btn_fullscreen.setToolTip("Pantalla Completa")
        btn_fullscreen.clicked.connect(self.toggle_fullscreen)
        controls_layout.addWidget(btn_fullscreen)
        
        btn_minimize = QPushButton("⬇️")
        btn_minimize.setFixedSize(60, 50)
        btn_minimize.setToolTip("Minimizar a Bandeja")
        btn_minimize.clicked.connect(self.hide)
        controls_layout.addWidget(btn_minimize)
        
        panel_layout.addLayout(controls_layout)
        
        # Slider de volumen mejorado
        if self.audio_ok:
            volume_label = QLabel("🔊 Control de Volumen")
            volume_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            panel_layout.addWidget(volume_label)
            
            volume_container = QHBoxLayout()
            volume_container.addWidget(QLabel("🔇"))
            
            self.volume_slider = QSlider(Qt.Orientation.Horizontal)
            self.volume_slider.setRange(0, 100)
            self.volume_slider.setValue(50)
            self.volume_slider.valueChanged.connect(self.change_volume)
            volume_container.addWidget(self.volume_slider)
            
            self.volume_label_value = QLabel("50%")
            self.volume_label_value.setFixedWidth(40)
            volume_container.addWidget(self.volume_label_value)
            volume_container.addWidget(QLabel("🔊"))
            
            panel_layout.addLayout(volume_container)
        
        btn_exit = QPushButton("🚪 Salir con Estilo")
        btn_exit.setStyleSheet("""
            QPushButton { 
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(220, 50, 50, 220),
                    stop:1 rgba(180, 20, 20, 200));
            }
            QPushButton:hover { 
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(250, 80, 80, 240),
                    stop:1 rgba(210, 40, 40, 220));
            }
        """)
        btn_exit.clicked.connect(self.close_with_animation)
        panel_layout.addWidget(btn_exit)
        
        # Configurar transparencia inicial
        self.transparency_level = 180
    
    def center_panel(self):
        """Centra el panel en la ventana"""
        window_width = self.width()
        window_height = self.height()
        panel_width = self.main_panel.width()
        panel_height = self.main_panel.height()
        
        x = (window_width - panel_width) // 2
        y = (window_height - panel_height) // 2
        
        self.main_panel.move(x, y)
    
    def resizeEvent(self, event):
        """Se ejecuta cuando se redimensiona la ventana"""
        # Redimensionar video de fondo
        self.video_widget.setGeometry(0, 0, self.width(), self.height())
        
        # Recentrar panel
        self.center_panel()
        
        super().resizeEvent(event)

    def keyPressEvent(self, event):
        """Manejar pulsaciones rápidas: 1 -> conversión, 2 -> tabla, 3 -> salir"""
        try:
            key = event.key()
            # PyQt6 enum names: Qt.Key.Key_1, etc.
            if key == Qt.Key.Key_1:
                # Ejecutar conversión de temperatura con animación
                self.execute_with_animation(self.convert_temperature)
                return
            elif key == Qt.Key.Key_2:
                # Mostrar tabla
                self.execute_with_animation(self.show_table)
                return
            elif key == Qt.Key.Key_3:
                # Cerrar con animación
                self.close_with_animation()
                return
        except Exception as e:
            print(f"Error manejando keyPressEvent: {e}")

        # Dejar que la implementación base maneje otras teclas
        super().keyPressEvent(event)
    
    def setup_animations(self):
        """Configurar animaciones profesionales"""
        self.fade_animation = QPropertyAnimation(self.main_panel, b"geometry")
        self.fade_animation.setDuration(500)
        self.fade_animation.setEasingCurve(QEasingCurve.Type.OutCubic)
    
    def setup_system_tray(self):
        """Configurar icono en bandeja del sistema"""
        try:
            self.tray_icon = QSystemTrayIcon(self)
            
            # Crear un icono simple usando QPixmap
            pixmap = QPixmap(16, 16)
            pixmap.fill(QColor(0, 255, 255))  # Cyan
            icon = QIcon(pixmap)
            self.tray_icon.setIcon(icon)
            
            # Menú contextual
            tray_menu = QMenu()
            tray_menu.addAction("🎮 Mostrar Launcher", self.show)
            tray_menu.addAction("🎵 Pausar/Reanudar", self.toggle_music)
            tray_menu.addSeparator()
            tray_menu.addAction("🚪 Salir", self.close)
            
            self.tray_icon.setContextMenu(tray_menu)
            self.tray_icon.activated.connect(self.tray_icon_activated)
            
            # Mostrar si el sistema lo soporta
            if QSystemTrayIcon.isSystemTrayAvailable():
                self.tray_icon.show()
                self.tray_icon.showMessage(
                    "🎮 Launcher Profesional",
                    "Launcher iniciado correctamente",
                    QSystemTrayIcon.MessageIcon.Information,
                    2000
                )
        except:
            pass  # Si no se puede crear el tray icon, continuamos sin él
    
    def tray_icon_activated(self, reason):
        """Manejar clicks en el icono de bandeja"""
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            if self.isVisible():
                self.hide()
            else:
                self.show()
                self.activateWindow()
    
    def execute_with_animation(self, function):
        """Ejecutar función con animación de carga"""
        if self.click_sound:
            self.click_sound.play()
        
        # Mostrar barra de progreso
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        
        # Simular carga
        self.load_timer = QTimer()
        self.load_progress = 0
        self.target_function = function
        
        def update_progress():
            self.load_progress += 20
            self.progress_bar.setValue(self.load_progress)
            if self.load_progress >= 100:
                self.load_timer.stop()
                self.progress_bar.setVisible(False)
                self.target_function()
        
        self.load_timer.timeout.connect(update_progress)
        self.load_timer.start(50)  # 250ms total
    
    def on_enter_pressed(self):
        """Detectar qué hacer cuando se presiona Enter"""
        text = self.input_field.text().strip()
        if text:
            try:
                # Si es un entero, mostrar tabla
                int(text)
                self.execute_with_animation(self.show_table)
            except ValueError:
                try:
                    # Si es un float, convertir temperatura
                    float(text)
                    self.execute_with_animation(self.convert_temperature)
                except ValueError:
                    # Si no es número, mostrar error elegante
                    self.show_elegant_error("Por favor, introduce un número válido")
    
    def show_elegant_error(self, message):
        """Mostrar error con estilo profesional"""
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("⚠️ Información")
        msg_box.setText(message)
        msg_box.setStyleSheet("""
            QMessageBox {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(60, 60, 60, 240),
                    stop:1 rgba(40, 40, 40, 220));
                color: orange;
                border-radius: 15px;
            }
            QMessageBox QLabel {
                color: orange;
                font-size: 14px;
                padding: 20px;
            }
            QMessageBox QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(255, 140, 0, 220),
                    stop:1 rgba(200, 100, 0, 200));
                color: white;
                border: none;
                border-radius: 10px;
                font-size: 14px;
                font-weight: bold;
                padding: 10px 20px;
                margin: 5px;
            }
        """)
        msg_box.exec()
    
    def close_with_animation(self):
        """Cerrar con animación elegante"""
        if self.click_sound:
            self.click_sound.play()
        
        # Animación de desvanecimiento
        self.fade_animation.setStartValue(self.main_panel.geometry())
        end_rect = QRect(
            self.main_panel.x() + 50,
            self.main_panel.y() + 50,
            self.main_panel.width() - 100,
            self.main_panel.height() - 100
        )
        self.fade_animation.setEndValue(end_rect)
        self.fade_animation.finished.connect(self.close)
        self.fade_animation.start()
        
    def convert_temperature(self):
        try:
            celsius = float(self.input_field.text())
            fahrenheit = (celsius * 9/5) + 32
            
            # Crear mensaje con formato mejorado
            result_text = f"🌡️ CONVERSIÓN DE TEMPERATURA 🌡️\n"
            result_text += "═" * 35 + "\n"
            result_text += f"{celsius:8.2f}°C = {fahrenheit:8.2f}°F\n"
            result_text += "═" * 35
            
            # Crear QMessageBox personalizado
            msg_box = QMessageBox(self)
            msg_box.setWindowTitle("Resultado de Conversión")
            msg_box.setText(result_text)
            msg_box.setFont(QFont("Courier New", 12))
            msg_box.setStyleSheet("""
                QMessageBox {
                    background-color: rgba(40, 40, 40, 240);
                    color: cyan;
                    border-radius: 15px;
                }
                QMessageBox QLabel {
                    color: cyan;
                    font-family: 'Courier New', monospace;
                    font-size: 14px;
                    padding: 20px;
                }
                QMessageBox QPushButton {
                    background-color: rgba(0, 100, 200, 200);
                    color: white;
                    border: none;
                    border-radius: 10px;
                    font-size: 14px;
                    font-weight: bold;
                    padding: 10px 20px;
                    margin: 5px;
                }
                QMessageBox QPushButton:hover {
                    background-color: rgba(0, 150, 255, 220);
                }
            """)
            msg_box.exec()
            
            self.input_field.clear()
        except ValueError:
            QMessageBox.warning(self, "Error", "Introduce un número válido")
    
    def show_table(self):
        try:
            num = int(self.input_field.text())
            
            # Crear tabla con formato mejorado
            table_lines = []
            table_lines.append(f"📊 TABLA DE MULTIPLICAR DEL {num} 📊")
            table_lines.append("═" * 30)
            
            for i in range(1, 11):
                result = num * i
                table_lines.append(f"{num:2d} × {i:2d} = {result:4d}")
            
            table_lines.append("═" * 30)
            
            # Unir con saltos de línea correctos
            table_text = "\n".join(table_lines)
            
            # Crear un QMessageBox personalizado con mejor formato
            msg_box = QMessageBox(self)
            msg_box.setWindowTitle(f"Tabla del {num}")
            msg_box.setText(table_text)
            msg_box.setFont(QFont("Courier New", 12))  # Fuente monospace para alineación
            msg_box.setStyleSheet("""
                QMessageBox {
                    background-color: rgba(40, 40, 40, 240);
                    color: cyan;
                    border-radius: 15px;
                }
                QMessageBox QLabel {
                    color: cyan;
                    font-family: 'Courier New', monospace;
                    font-size: 14px;
                    padding: 20px;
                }
                QMessageBox QPushButton {
                    background-color: rgba(0, 100, 200, 200);
                    color: white;
                    border: none;
                    border-radius: 10px;
                    font-size: 14px;
                    font-weight: bold;
                    padding: 10px 20px;
                    margin: 5px;
                }
                QMessageBox QPushButton:hover {
                    background-color: rgba(0, 150, 255, 220);
                }
            """)
            msg_box.exec()
            
            self.input_field.clear()
        except ValueError:
            QMessageBox.warning(self, "Error", "Introduce un número entero")
    
    def toggle_music(self):
        if self.audio_ok:
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.pause()
            else:
                pygame.mixer.music.unpause()
    
    def change_volume(self, value):
        if self.audio_ok:
            pygame.mixer.music.set_volume(value / 100)
            # Actualizar etiqueta de volumen
            if hasattr(self, 'volume_label_value'):
                self.volume_label_value.setText(f"{value}%")
    
    def change_transparency(self):
        # Cambiar nivel de transparencia con efecto
        if self.click_sound:
            self.click_sound.play()
            
        self.transparency_level = 100 if self.transparency_level == 180 else 180
        
        # Gradientes dinámicos según transparencia
        if self.transparency_level == 180:
            bg_gradient = "stop:0 rgba(40, 40, 40, 200), stop:0.5 rgba(30, 30, 30, 180), stop:1 rgba(20, 20, 20, 160)"
        else:
            bg_gradient = "stop:0 rgba(60, 60, 60, 150), stop:0.5 rgba(50, 50, 50, 120), stop:1 rgba(40, 40, 40, 100)"
        
        self.main_panel.setStyleSheet(f"""
            QWidget#main_panel {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, {bg_gradient});
                border-radius: 25px;
                border: 2px solid qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 cyan, stop:0.5 #00BFFF, stop:1 cyan);
            }}
            QPushButton {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(70, 130, 200, 220),
                    stop:1 rgba(30, 90, 160, 200));
                color: white;
                border: none;
                border-radius: 15px;
                font-size: 16px;
                font-weight: bold;
                padding: 15px;
                margin: 5px;
            }}
            QPushButton:hover {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(100, 160, 230, 240),
                    stop:1 rgba(60, 120, 190, 220));
            }}
            QPushButton:pressed {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(40, 100, 170, 200),
                    stop:1 rgba(20, 70, 140, 180));
            }}
            QLineEdit {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 rgba(255, 255, 255, 230),
                    stop:1 rgba(240, 240, 240, 200));
                border: 2px solid #4CAF50;
                border-radius: 15px;
                padding: 12px;
                font-size: 16px;
                margin: 5px;
            }}
            QLineEdit:focus {{
                border: 2px solid cyan;
                background: rgba(255, 255, 255, 250);
            }}
            QLabel {{
                color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 cyan, stop:0.5 white, stop:1 cyan);
                font-weight: bold;
                margin: 5px;
            }}
            QSlider::groove:horizontal {{
                border: 2px solid #4CAF50;
                height: 8px;
                background: rgba(255, 255, 255, 100);
                border-radius: 4px;
            }}
            QSlider::handle:horizontal {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 cyan, stop:1 #00BFFF);
                border: 2px solid white;
                width: 18px;
                margin: -5px 0;
                border-radius: 9px;
            }}
        """)
    
    def toggle_fullscreen(self):
        if self.isFullScreen():
            self.showNormal()
        else:
            self.showFullScreen()

def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')  # Estilo moderno
    
    # Configurar paleta oscura
    palette = QPalette()
    palette.setColor(QPalette.ColorRole.Window, QColor(53, 53, 53))
    palette.setColor(QPalette.ColorRole.WindowText, QColor(255, 255, 255))
    app.setPalette(palette)
    
    launcher = LauncherQt()
    launcher.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()