# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_main.ui'
## Modified for Music Collection App
################################################################################

from PySide6.QtCore import (QCoreApplication, QMetaObject, QRect, QSize, Qt)
from PySide6.QtGui import QFont, QIcon
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QHeaderView,
                               QLabel, QLineEdit, QMainWindow, QPushButton, QSizePolicy,
                               QTableView, QVBoxLayout, QWidget)


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1000, 700)
        MainWindow.setMinimumSize(QSize(800, 600))

        font = QFont()
        font.setFamilies([u"Noto Sans SC"])
        MainWindow.setFont(font)
        MainWindow.setStyleSheet(u"""
            font-family: Noto Sans SC;
            background-color: qlineargradient(spread:pad, x1:1, y1:1, x2:0, y2:0, 
                stop:0 rgba(81, 0, 135, 255), stop:0.427447 rgba(41, 61, 132, 235), 
                stop:1 rgba(155, 79, 165, 255));
        """)

        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.main_layout = QVBoxLayout(self.centralwidget)
        self.main_layout.setObjectName(u"main_layout")
        self.main_layout.setSpacing(15)
        self.main_layout.setContentsMargins(20, 20, 20, 20)

        # Верхняя панель с заголовком и поиском
        self.top_frame = QFrame(self.centralwidget)
        self.top_frame.setObjectName(u"top_frame")
        self.top_frame.setStyleSheet(
            u"background-color: rgba(255, 255, 255, 30); border: 1px solid rgba(255,255,255,40); border-radius: 7px;")

        self.top_layout = QHBoxLayout(self.top_frame)
        self.top_layout.setContentsMargins(20, 15, 20, 15)

        # Заголовок
        self.app_title = QLabel(self.top_frame)
        self.app_title.setObjectName(u"app_title")
        title_font = QFont()
        title_font.setFamilies([u"Noto Sans SC"])
        title_font.setPointSize(18)
        title_font.setBold(True)
        self.app_title.setFont(title_font)
        self.app_title.setStyleSheet("color: white; background: none;")
        self.top_layout.addWidget(self.app_title)

        self.top_layout.addStretch()

        # Поиск
        self.search_label = QLabel(self.top_frame)
        self.search_label.setText("🔍 Поиск:")
        self.search_label.setStyleSheet("color: white; font-size: 12pt; background: none;")
        self.top_layout.addWidget(self.search_label)

        self.search_line = QLineEdit(self.top_frame)
        self.search_line.setObjectName(u"search_line")
        self.search_line.setMinimumWidth(200)
        self.search_line.setStyleSheet(u"""
            font-size: 12pt; 
            color: white; 
            padding: 5px 10px; 
            background: rgba(255,255,255,20); 
            border: 1px solid rgba(255,255,255,40); 
            border-radius: 5px;
        """)
        self.search_line.setPlaceholderText("Поиск по названию или исполнителю...")
        self.top_layout.addWidget(self.search_line)

        self.main_layout.addWidget(self.top_frame)

        # Панель кнопок
        self.btn_frame = QFrame(self.centralwidget)
        self.btn_frame.setObjectName(u"btn_frame")
        self.btn_frame.setStyleSheet(u"background-color: transparent;")

        self.btn_layout = QHBoxLayout(self.btn_frame)
        self.btn_layout.setSpacing(20)
        self.btn_layout.setContentsMargins(0, 0, 0, 0)

        # Кнопка "Создать"
        self.btn_create = QPushButton(self.btn_frame)
        self.btn_create.setObjectName(u"btn_create")
        self.btn_create.setMinimumSize(QSize(150, 45))
        btn_font = QFont()
        btn_font.setFamilies([u"Noto Sans SC"])
        btn_font.setBold(True)
        self.btn_create.setFont(btn_font)
        self.btn_create.setStyleSheet(u"""
            QPushButton{
                color: white;
                background-color: rgba(255,255,255,30);
                border: 1px solid rgba(255,255,255,40);
                border-radius: 7px;
            }
            QPushButton:hover{
                background-color: rgba(255,255,255,50);
            }
            QPushButton:pressed{
                background-color: rgba(255,255,255,70);
            }
        """)
        self.btn_create.setText("➕ Создать")
        self.btn_layout.addWidget(self.btn_create)

        # Кнопка "Редактировать"
        self.btn_edit = QPushButton(self.btn_frame)
        self.btn_edit.setObjectName(u"btn_edit")
        self.btn_edit.setMinimumSize(QSize(150, 45))
        self.btn_edit.setFont(btn_font)
        self.btn_edit.setStyleSheet(u"""
            QPushButton{
                color: white;
                background-color: rgba(255,255,255,30);
                border: 1px solid rgba(255,255,255,40);
                border-radius: 7px;
            }
            QPushButton:hover{
                background-color: rgba(255,255,255,50);
            }
            QPushButton:pressed{
                background-color: rgba(255,255,255,70);
            }
        """)
        self.btn_edit.setText("✏️ Редактировать")
        self.btn_layout.addWidget(self.btn_edit)

        # Кнопка "Сохранить"
        self.btn_save = QPushButton(self.btn_frame)
        self.btn_save.setObjectName(u"btn_save")
        self.btn_save.setMinimumSize(QSize(150, 45))
        self.btn_save.setFont(btn_font)
        self.btn_save.setStyleSheet(u"""
            QPushButton{
                color: white;
                background-color: rgba(255,255,255,30);
                border: 1px solid rgba(255,255,255,40);
                border-radius: 7px;
            }
            QPushButton:hover{
                background-color: rgba(255,255,255,50);
            }
            QPushButton:pressed{
                background-color: rgba(255,255,255,70);
            }
        """)
        self.btn_save.setText("💾 Сохранить")
        self.btn_layout.addWidget(self.btn_save)

        self.btn_layout.addStretch()

        # Кнопка "Удалить" (дополнительно, для удобства)
        self.btn_delete = QPushButton(self.btn_frame)
        self.btn_delete.setObjectName(u"btn_delete")
        self.btn_delete.setMinimumSize(QSize(150, 45))
        self.btn_delete.setFont(btn_font)
        self.btn_delete.setStyleSheet(u"""
            QPushButton{
                color: white;
                background-color: rgba(255,255,255,30);
                border: 1px solid rgba(255,255,255,40);
                border-radius: 7px;
            }
            QPushButton:hover{
                background-color: rgba(255,255,255,50);
            }
            QPushButton:pressed{
                background-color: rgba(255,255,255,70);
            }
        """)
        self.btn_delete.setText("🗑️ Удалить")
        self.btn_layout.addWidget(self.btn_delete)

        self.main_layout.addWidget(self.btn_frame)

        # Таблица
        self.tableView = QTableView(self.centralwidget)
        self.tableView.setObjectName(u"tableView")
        self.tableView.setStyleSheet(u"""
            QTableView {
                background-color: rgba(255, 255, 255, 30);
                border: 1px solid rgba(255,255,255,40);
                border-radius: 7px;
                color: white;
                gridline-color: rgba(255,255,255,30);
            }
            QHeaderView::section {
                background-color: rgba(0, 0, 0, 50);
                color: white;
                border: none;
                height: 40px;
                font-size: 13pt;
                font-weight: bold;
                padding: 5px;
            }
            QTableView::item {
                border-style: none;
                border-bottom: 1px solid rgba(255,255,255,30);
                padding: 5px;
            }
            QTableView::item:selected {
                background-color: rgba(255, 255, 255, 50);
                color: white;
            }
        """)
        self.tableView.setAlternatingRowColors(True)
        self.tableView.setSelectionBehavior(QTableView.SelectRows)
        self.tableView.setSortingEnabled(True)
        self.tableView.horizontalHeader().setStretchLastSection(True)
        self.tableView.verticalHeader().setVisible(False)

        self.main_layout.addWidget(self.tableView)

        # Статус бар (опционально)
        self.status_frame = QFrame(self.centralwidget)
        self.status_frame.setStyleSheet("background: rgba(255,255,255,20); border-radius: 5px;")
        self.status_layout = QHBoxLayout(self.status_frame)
        self.status_layout.setContentsMargins(10, 5, 10, 5)

        self.status_label = QLabel(self.status_frame)
        self.status_label.setText("Готово")
        self.status_label.setStyleSheet("color: white; font-size: 10pt;")
        self.status_layout.addWidget(self.status_label)
        self.status_layout.addStretch()

        self.main_layout.addWidget(self.status_frame)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Music Collection Manager", None))
        self.app_title.setText(QCoreApplication.translate("MainWindow", u"🎵 Музыкальная коллекция", None))