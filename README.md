# UST-pythonweb-hw-06

Домашня робота №6: PostgreSQL + SQLAlchemy + Alembic.

## Структура

| Файл | Опис |
|------|------|
| `models.py` | SQLAlchemy моделі: `Group`, `Teacher`, `Subject`, `Student`, `Grade` |
| `database.py` | Підключення до БД та сесія SQLAlchemy |
| `migrations/` | Alembic міграції |
| `seed.py` | Наповнення БД тестовими даними через Faker |
| `my_select.py` | 10 основних запитів і 2 бонусні |
| `main.py` | CLI для CRUD операцій через argparse |

## Встановлення

```bash
pip install -r requirements.txt
```

Скопіюйте `.env.example` у `.env` та вкажіть параметри підключення до PostgreSQL.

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
| `select_1()` | Топ 5 студентів за середнім балом |
| `select_2(subject_id)` | Студент із найвищим середнім балом з предмета |
| `select_3(subject_id)` | Середній бал у групах з предмета |
| `select_4()` | Середній бал по всій таблиці оцінок |
| `select_5(teacher_id)` | Курси певного викладача |
| `select_6(group_id)` | Список студентів певної групи |
| `select_7(group_id, subject_id)` | Оцінки студентів групи з предмета |
| `select_8(teacher_id)` | Середній бал, який ставить викладач |
| `select_9(student_id)` | Курси, які відвідує студент |
| `select_10(student_id, teacher_id)` | Курси студента у певного викладача |
| `select_11(teacher_id, student_id)` | Бонус: середній бал, який викладач ставить студенту |
| `select_12(group_id, subject_id)` | Бонус: оцінки групи з предмета на останньому занятті |

## Тести

Інтеграційні тести покривають усі 12 запитів (`test_queries.py`).
Перед запуском потрібна запущена та заповнена БД.

```bash
python -m pytest test_queries.py -v
```
