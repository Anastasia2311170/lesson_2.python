import random
from sqlalchemy import create_engine
from sqlalchemy.sql import text

db_connection_string = "postgresql://myuser:mypassword@localhost:5432/QA"
db = create_engine(db_connection_string)


def get_test_id():

    while True:
        ran_id = random.randint(100_000, 999_999)
        rows = db.execute(
            text("SELECT * FROM student WHERE user_id = :uid"), {"uid": ran_id}
        ).fetchall()
        if not rows:
            return ran_id


def test_insert():
    random_id = get_test_id()
    sql_statement = text(
        "INSERT INTO student(user_id, level) VALUES (:new_id, :new_level)"
    )
    db.execute(sql_statement, {"new_id": random_id, "new_level": "Beginner"})
    rows = db.execute(
        text("SELECT * FROM student WHERE user_id = :uid"), {"uid": random_id}
    ).fetchall()
    assert len(rows) == 1, "Запись не добавлена"
    db.execute(text(
        "DELETE FROM student WHERE user_id = :uid"), {"uid": random_id})


def test_update():
    random_id = get_test_id()
    db.execute(text(
        "INSERT INTO student(user_id, level) VALUES (:new_id, :new_level)"),
        {"new_id": random_id, "new_level": "Beginner"},
    )
    db.execute(
        text("UPDATE student SET level = :new_level WHERE user_id = :uid"),
        {"new_level": "Elementary", "uid": random_id},
    )
    rows = db.execute(text(
        "SELECT * FROM student WHERE user_id = :uid AND level = :new_level"),
        {"uid": random_id, "new_level": "Elementary"},
    ).fetchall()
    assert len(rows) == 1, "Уровень не обновился"

    db.execute(text(
        "DELETE FROM student WHERE user_id = :uid"), {"uid": random_id})


def test_delete():
    random_id = get_test_id()
    db.execute(text(
        "INSERT INTO student(user_id, level) VALUES (:new_id, :new_level)"),
        {"new_id": random_id, "new_level": "Beginner"},
    )
    db.execute(text(
        "DELETE from student where user_id= :uid"), {"uid": random_id})
    rows = db.execute(
        text("SELECT * FROM student WHERE user_id = :uid"), {"uid": random_id}
    ).fetchall()
    assert len(rows) == 0, "Запись не удалена"
