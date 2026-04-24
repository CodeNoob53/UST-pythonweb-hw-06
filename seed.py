import random
from datetime import date, timedelta

from faker import Faker
from sqlalchemy.exc import IntegrityError

from database import get_session
from models import Group, Teacher, Subject, Student, Grade

fake = Faker("uk_UA")

NUM_GROUPS = 3
NUM_TEACHERS = 5
NUM_SUBJECTS = 7
NUM_STUDENTS = 40
MAX_GRADES_PER_STUDENT = 20

GROUP_NAMES = ["AD-101", "AD-102", "AD-103"]
SUBJECT_NAMES = [
    "Математичний аналіз",
    "Лінійна алгебра",
    "Алгоритми та структури даних",
    "Бази даних",
    "Операційні системи",
    "Мережеві технології",
    "Веб-розробка",
]


def random_date(start_year: int = 2023, end_year: int = 2024) -> date:
    start = date(start_year, 9, 1)
    end = date(end_year, 6, 30)
    delta = (end - start).days
    return start + timedelta(days=random.randint(0, delta))


def seed() -> None:
    session = get_session()
    try:
        # Groups
        groups = []
        for name in GROUP_NAMES:
            group = Group(name=name)
            session.add(group)
            groups.append(group)
        session.flush()

        # Teachers
        teachers = []
        for _ in range(NUM_TEACHERS):
            teacher = Teacher(name=fake.name())
            session.add(teacher)
            teachers.append(teacher)
        session.flush()

        # Subjects — assign one teacher each
        subjects = []
        for name in SUBJECT_NAMES:
            subject = Subject(name=name, teacher=random.choice(teachers))
            session.add(subject)
            subjects.append(subject)
        session.flush()

        # Students
        students = []
        for _ in range(NUM_STUDENTS):
            student = Student(name=fake.name(), group=random.choice(groups))
            session.add(student)
            students.append(student)
        session.flush()

        # Grades — up to MAX_GRADES_PER_STUDENT per student across all subjects
        for student in students:
            # Pick a random subset of subjects to grade (at least 1, at most all)
            graded_subjects = random.sample(subjects, k=random.randint(1, len(subjects)))
            grades_added = 0
            for subject in graded_subjects:
                if grades_added >= MAX_GRADES_PER_STUDENT:
                    break
                grade = Grade(
                    student=student,
                    subject=subject,
                    grade=round(random.uniform(2.0, 5.0), 2),
                    date_received=random_date(),
                )
                session.add(grade)
                grades_added += 1

        session.commit()
        print(f"Seeded: {NUM_GROUPS} groups, {NUM_TEACHERS} teachers, "
              f"{NUM_SUBJECTS} subjects, {NUM_STUDENTS} students.")
    except IntegrityError as e:
        session.rollback()
        print(f"Seed failed: {e}")
    finally:
        session.close()


if __name__ == "__main__":
    seed()
