# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'new_transaction.ui'
## Modified for Music Collection App
################################################################################

from PySide6.QtCore import (QCoreApplication, QMetaObject, QRect, QSize, Qt)
from PySide6.QtGui import QFont, QIcon, QPixmap
from PySide6.QtWidgets import (QApplication, QDialog, QFrame, QHBoxLayout,
                               QLabel, QLineEdit, QPushButton, QSpinBox, QVBoxLayout, QWidget, QDialogButtonBox, QTimeEdit)


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(400, 550)
        Dialog.setStyleSheet(u"font-family: Noto Sans SC;\n"
                             "background-color: qlineargradient(spread:pad, x1:1, y1:1, x2:0, y2:0, stop:0 rgba(81, 0, 135, 255), stop:0.427447 rgba(41, 61, 132, 235), stop:1 rgba(155, 79, 165, 255));")

        self.verticalLayout = QVBoxLayout(Dialog)
        self.verticalLayout.setObjectName(u"verticalLayout")

        # Основной фрейм
        self.main_frame = QFrame(Dialog)
        self.main_frame.setObjectName(u"main_frame")
        self.main_frame.setStyleSheet(u"background-color: rgba(255, 255, 255, 30); \n"
                                      "border: 1px solid rgba(255,255,255,40);\n"
                                      "border-radius: 7px;")
        self.main_frame.setFrameShape(QFrame.NoFrame)

        self.frame_layout = QVBoxLayout(self.main_frame)
        self.frame_layout.setContentsMargins(20, 20, 20, 20)
        self.frame_layout.setSpacing(15)

        # Заголовок
        self.title_label = QLabel(self.main_frame)
        self.title_label.setObjectName(u"title_label")
        font_title = QFont()
        font_title.setFamilies([u"Noto Sans SC"])
        font_title.setPointSize(20)
        font_title.setBold(True)
        self.title_label.setFont(font_title)
        self.title_label.setStyleSheet(u"color: white; font-weight: bold; background: none; border: none;")
        self.title_label.setAlignment(Qt.AlignCenter)
        self.frame_layout.addWidget(self.title_label)

        # Поле для названия песни
        self.title_input_label = QLabel(self.main_frame)
        self.title_input_label.setText("Название песни *")
        self.title_input_label.setStyleSheet("color: white; font-size: 14pt; background: none;")
        self.frame_layout.addWidget(self.title_input_label)

        self.title_input = QLineEdit(self.main_frame)
        self.title_input.setObjectName(u"title_input")
        self.title_input.setStyleSheet(
            u"font-size: 14pt; color: white; padding: 8px; background: rgba(255,255,255,20); border: 1px solid rgba(255,255,255,40); border-radius: 5px;")
        self.title_input.setPlaceholderText("Введите название песни")
        self.frame_layout.addWidget(self.title_input)

        # Поле для исполнителя
        self.artist_input_label = QLabel(self.main_frame)
        self.artist_input_label.setText("Исполнитель *")
        self.artist_input_label.setStyleSheet("color: white; font-size: 14pt; background: none;")
        self.frame_layout.addWidget(self.artist_input_label)

        self.artist_input = QLineEdit(self.main_frame)
        self.artist_input.setObjectName(u"artist_input")
        self.artist_input.setStyleSheet(
            u"font-size: 14pt; color: white; padding: 8px; background: rgba(255,255,255,20); border: 1px solid rgba(255,255,255,40); border-radius: 5px;")
        self.artist_input.setPlaceholderText("Введите имя исполнителя")
        self.frame_layout.addWidget(self.artist_input)

        # Продолжительность (с меткой)
        self.duration_label = QLabel(self.main_frame)
        self.duration_label.setText("Продолжительность (мм:сс)")
        self.duration_label.setStyleSheet("color: white; font-size: 14pt; background: none;")
        self.frame_layout.addWidget(self.duration_label)

        self.duration_input = QTimeEdit(self.main_frame)
        self.duration_input.setObjectName(u"duration_input")
        self.duration_input.setDisplayFormat("mm:ss")
        self.duration_input.setStyleSheet("""
            QTimeEdit {
                font-size: 14pt;
                color: white;
                padding: 8px;
                background: rgba(255,255,255,20);
                border: 1px solid rgba(255,255,255,40);
                border-radius: 5px;
            }
            QTimeEdit::up-button {
                width: 20px;
                background: rgba(255,255,255,30);
                border: none;
                border-top-right-radius: 5px;
            }
            QTimeEdit::down-button {
                width: 20px;
                background: rgba(255,255,255,30);
                border: none;
                border-bottom-right-radius: 5px;
            }
            QTimeEdit::up-button:hover {
                background: rgba(255,255,255,60);
            }
            QTimeEdit::down-button:hover {
                background: rgba(255,255,255,60);
            }
        """)
        self.frame_layout.addWidget(self.duration_input)

        # Оценка (с меткой)
        self.rating_label = QLabel(self.main_frame)
        self.rating_label.setText("Оценка (1-5)")
        self.rating_label.setStyleSheet("color: white; font-size: 14pt; background: none;")
        self.frame_layout.addWidget(self.rating_label)

        self.rating_input = QSpinBox(self.main_frame)
        self.rating_input.setObjectName(u"rating_input")
        self.rating_input.setMinimum(1)
        self.rating_input.setMaximum(5)
        self.rating_input.setValue(3)
        self.rating_input.setStyleSheet("""
            QSpinBox {
                font-size: 14pt;
                color: white;
                padding: 5px;
                background: rgba(255,255,255,20);
                border: 1px solid rgba(255,255,255,40);
                border-radius: 5px;
            }
            QSpinBox::up-button {
                width: 20px;
                background: rgba(255,255,255,30);
                border: none;
                border-top-right-radius: 5px;
            }
            QSpinBox::down-button {
                width: 20px;
                background: rgba(255,255,255,30);
                border: none;
                border-bottom-right-radius: 5px;
            }
            QSpinBox::up-button:hover {
                background: rgba(255,255,255,60);
            }
            QSpinBox::down-button:hover {
                background: rgba(255,255,255,60);
            }
        """)
        self.frame_layout.addWidget(self.rating_input)

        # Загрузка изображения
        self.image_button = QPushButton(self.main_frame)
        self.image_button.setObjectName(u"image_button")
        self.image_button.setText("Загрузить обложку альбома")
        self.image_button.setStyleSheet(u"QPushButton{\n"
                                        "	color: white;\n"
                                        "     background-color:rgba(255,255,255,30);\n"
                                        "     border: 1px solid rgba(255,255,255,40);\n"
                                        "     border-radius:7px;\n"
                                        "     padding: 10px;\n"
                                        "}\n"
                                        "QPushButton:hover{\n"
                                        "background-color:rgba(255,255,255,50);\n"
                                        "}")
        self.frame_layout.addWidget(self.image_button)

        # Превью изображения
        self.image_preview = QLabel(self.main_frame)
        self.image_preview.setObjectName(u"image_preview")
        self.image_preview.setMinimumSize(QSize(100, 100))
        self.image_preview.setMaximumSize(QSize(150, 150))
        self.image_preview.setStyleSheet(
            "background: rgba(255,255,255,20); border: 1px solid rgba(255,255,255,40); border-radius: 5px;")
        self.image_preview.setAlignment(Qt.AlignCenter)
        self.image_preview.setText("Нет изображения")
        self.frame_layout.addWidget(self.image_preview)

        # Кнопки OK/Cancel
        self.button_box = QDialogButtonBox(self.main_frame)
        self.button_box.setObjectName(u"button_box")
        self.button_box.setStandardButtons(QDialogButtonBox.Cancel | QDialogButtonBox.Ok)
        self.button_box.setStyleSheet(
            "QPushButton { color: white; background: rgba(255,255,255,30); border: 1px solid rgba(255,255,255,40); border-radius: 5px; padding: 8px; }")
        self.frame_layout.addWidget(self.button_box)

        self.verticalLayout.addWidget(self.main_frame)

        self.retranslateUi(Dialog)
        QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Композиция", None))
        self.title_label.setText(QCoreApplication.translate("Dialog", u"Добавить композицию", None))