# UST-pythonweb-hw-06

Домашня робота №6 — PostgreSQL + SQLAlchemy + Alembic

## Структура

| Файл | Опис |
|------|------|
| `models.py` | SQLAlchemy моделі (Group, Teacher, Subject, Student, Grade) |
| `database.py` | Підключення до БД, сесія |
| `migrations/` | Alembic міграції |
| `seed.py` | Наповнення БД тестовими даними через Faker |
| `my_select.py` | 10 запитів (+ 2 бонусних) |
| `main.py` | CLI для CRUD операцій (argparse) |

## Встановлення

```bash
pip install -r requirements.txt
```

Скопіювати `.env.example` → `.env` та вказати параметри підключення до БД.

## Запуск

```bash
# Застосувати міграції
alembic upgrade head

# Заповнити БД
python seed.py

# Виконати запити
python my_select.py
```

## CLI (бонус)

```bash
python main.py -a create -m Teacher -n "Boris Jonson"
python main.py -a list   -m Teacher
python main.py -a update -m Teacher --id 1 -n "Andry Bezos"
python main.py -a remove -m Teacher --id 1

python main.py -a create -m Group -n "AD-104"
python main.py -a create -m Student -n "John Doe" --group_id 1
python main.py -a create -m Subject -n "Physics" --teacher_id 2
```

## Запити

| Функція | Опис |
|---------|------|
| `select_1` | Топ 5 студентів за середнім балом |
| `select_2(subject_id)` | Студент з найвищим середнім балом з предмета |
| `select_3(subject_id)` | Середній бал по групах з предмета |
| `select_4` | Середній бал по всій таблиці оцінок |
| `select_5(teacher_id)` | Курси певного викладача |
| `select_6(group_id)` | Список студентів групи |
| `select_7(group_id, subject_id)` | Оцінки групи з предмета |
| `select_8(teacher_id)` | Середній бал викладача |
| `select_9(student_id)` | Курси студента |
| `select_10(student_id, teacher_id)` | Курси студента у певного викладача |
| `select_11(teacher_id, student_id)` | ⭐ Середній бал викладача студенту |
| `select_12(group_id, subject_id)` | ⭐ Оцінки групи з предмета на останньому занятті |

## Тести

Інтеграційні тести покривають усі 12 запитів (`test_queries.py`).  
Вимога: БД запущена і заповнена (`seed.py`).

```bash
python -m pytest test_queries.py -v
```

Результат: **30 passed**
