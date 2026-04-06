import os
import shutil
from PySide6.QtSql import QSqlDatabase, QSqlQuery


class Data:
    def __init__(self):
        self.db = QSqlDatabase.addDatabase("QSQLITE")
        self.db.setDatabaseName("music.db")
        self.db.open()

        # Создаём таблицу если нет
        query = QSqlQuery()
        query.exec("""
            CREATE TABLE IF NOT EXISTS music_tracks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                artist TEXT,
                duration TEXT,
                rating INTEGER,
                image TEXT
            )
        """)

        # Папка для картинок
        if not os.path.exists("covers"):
            os.mkdir("covers")

    def insert(self, title, artist, duration, rating, image_path):
        img_name = None
        if image_path:
            img_name = f"covers/{title}_{artist}.png".replace(" ", "_")
            shutil.copy(image_path, img_name)

        query = QSqlQuery()
        query.prepare("INSERT INTO music_tracks (title, artist, duration, rating, image) VALUES (?, ?, ?, ?, ?)")
        query.addBindValue(title)
        query.addBindValue(artist)
        query.addBindValue(duration)
        query.addBindValue(rating)
        query.addBindValue(img_name)
        query.exec()

    def update(self, id, title, artist, duration, rating, image_path):
        img_name = None
        if image_path:
            img_name = f"covers/{title}_{artist}.png".replace(" ", "_")
            shutil.copy(image_path, img_name)

        query = QSqlQuery()
        query.prepare("UPDATE music_tracks SET title=?, artist=?, duration=?, rating=?, image=? WHERE id=?")
        query.addBindValue(title)
        query.addBindValue(artist)
        query.addBindValue(duration)
        query.addBindValue(rating)
        query.addBindValue(img_name)
        query.addBindValue(id)
        query.exec()

    def delete(self, id):
        query = QSqlQuery()
        query.prepare("DELETE FROM music_tracks WHERE id=?")
        query.addBindValue(id)
        query.exec()

    def get_all(self):
        query = QSqlQuery("SELECT * FROM music_tracks")
        result = []
        while query.next():
            result.append({
                "id": query.value(0),
                "title": query.value(1),
                "artist": query.value(2),
                "duration": query.value(3),
                "rating": query.value(4),
                "image": query.value(5)
            })
        return result