import sys
import os
from PySide6.QtWidgets import *
from PySide6.QtCore import Qt, QTime, QThread, Signal
from PySide6.QtGui import QPixmap
from PySide6.QtSql import QSqlTableModel
from ui_main import Ui_MainWindow
from new_transaction import Ui_Dialog
from connection import Data


class SaveThread(QThread):
    finished = Signal(str)  # сигнал с сообщением об окончании
    error = Signal(str)  # сигнал об ошибке

    def __init__(self, db, filename):
        super().__init__()
        self.db = db
        self.filename = filename

    def run(self):
        try:
            import json
            from datetime import datetime
            data = self.db.get_all()
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            self.finished.emit(f"Сохранено в {self.filename}")
        except Exception as e:
            self.error.emit(f"Ошибка: {str(e)}")
class MusicCollection(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.db = Data()

        # Кнопки
        self.ui.btn_create.clicked.connect(self.add)
        self.ui.btn_edit.clicked.connect(self.edit)
        self.ui.btn_delete.clicked.connect(self.delete)
        self.ui.btn_save.clicked.connect(self.save)

        # Поиск
        self.ui.search_line.textChanged.connect(self.search)

        # Таблица
        self.model = QSqlTableModel(self)
        self.model.setTable("music_tracks")
        self.model.select()
        self.model.setHeaderData(1, Qt.Horizontal, "Название")
        self.model.setHeaderData(2, Qt.Horizontal, "Исполнитель")
        self.model.setHeaderData(3, Qt.Horizontal, "Длительность")
        self.model.setHeaderData(4, Qt.Horizontal, "Оценка")
        self.ui.tableView.setModel(self.model)
        self.ui.tableView.hideColumn(0)
        self.ui.tableView.hideColumn(5)
        self.ui.tableView.setColumnWidth(1, 250)
        self.ui.tableView.setColumnWidth(2, 200)
        self.ui.tableView.setColumnWidth(3, 100)

        self.current_image = None
        self.edit_id = None

    def add(self):
        self.edit_id = None
        self.open_dialog("Добавить")

    def edit(self):
        row = self.ui.tableView.currentIndex().row()
        if row < 0:
            QMessageBox.warning(self, "Ошибка", "Выберите строку")
            return
        self.edit_id = self.model.record(row).value(0)
        self.open_dialog("Редактировать")

        # Заполняем поля
        r = self.model.record(row)
        self.dlg.ui.title_input.setText(r.value(1))
        self.dlg.ui.artist_input.setText(r.value(2))

        # Для QTimeEdit
        duration_str = r.value(3)
        if duration_str:
            parts = duration_str.split(":")
            if len(parts) == 2:
                time = QTime(0, int(parts[0]), int(parts[1]))
                self.dlg.ui.duration_input.setTime(time)

        self.dlg.ui.rating_input.setValue(r.value(4) if r.value(4) else 3)

        # Показываем картинку если есть
        img = r.value(5)
        if img and os.path.exists(img):
            self.dlg.ui.image_preview.setPixmap(QPixmap(img).scaled(100, 100, Qt.KeepAspectRatio))

    def open_dialog(self, title):
        self.dlg = QDialog()
        self.dlg.ui = Ui_Dialog()
        self.dlg.ui.setupUi(self.dlg)
        self.dlg.ui.title_label.setText(title)
        self.dlg.ui.image_button.clicked.connect(self.load_image)
        self.dlg.ui.button_box.accepted.connect(self.save_track)
        self.dlg.ui.button_box.rejected.connect(self.dlg.close)
        self.dlg.show()

    def load_image(self):
        path, _ = QFileDialog.getOpenFileName(self, "Выберите обложку", "", "*.png *.jpg *.jpeg")
        if path:
            self.current_image = path
            pix = QPixmap(path)
            if not pix.isNull():
                self.dlg.ui.image_preview.setPixmap(pix.scaled(100, 100, Qt.KeepAspectRatio))

    def save_track(self):
        title = self.dlg.ui.title_input.text().strip()
        artist = self.dlg.ui.artist_input.text().strip()
        if not title or not artist:
            QMessageBox.warning(self, "Ошибка", "Название и исполнитель обязательны")
            return

        # QTimeEdit сам даёт корректное время
        duration = self.dlg.ui.duration_input.time().toString("mm:ss")
        rating = self.dlg.ui.rating_input.value()

        if self.edit_id:
            self.db.update(self.edit_id, title, artist, duration, rating, self.current_image)
        else:
            self.db.insert(title, artist, duration, rating, self.current_image)

        self.model.select()
        self.dlg.close()
        self.current_image = None

    def delete(self):
        row = self.ui.tableView.currentIndex().row()
        if row < 0:
            return
        if QMessageBox.question(self, "Удалить", "Точно?") == QMessageBox.Yes:
            self.db.delete(self.model.record(row).value(0))
            self.model.select()

    def save(self):
        from datetime import datetime
        filename = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

        self.ui.status_label.setText("Сохраняю...")
        self.ui.btn_save.setEnabled(False)  # блокируем кнопку

        self.save_thread = SaveThread(self.db, filename)
        self.save_thread.finished.connect(self.on_save_finished)
        self.save_thread.error.connect(self.on_save_error)
        self.save_thread.start()

    def on_save_finished(self, message):
        self.ui.status_label.setText(message)
        self.ui.btn_save.setEnabled(True)
        QMessageBox.information(self, "Готово", message)

    def on_save_error(self, message):
        self.ui.status_label.setText("Ошибка сохранения")
        self.ui.btn_save.setEnabled(True)
        QMessageBox.warning(self, "Ошибка", message)

    def search(self, text):
        if text:
            self.model.setFilter(f"Title LIKE '%{text}%' OR Artist LIKE '%{text}%'")
        else:
            self.model.setFilter("")
        self.model.select()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MusicCollection()
    window.show()
    sys.exit(app.exec())