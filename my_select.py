from sqlalchemy import func, desc

from database import get_session
from models import Student, Grade, Subject, Teacher, Group


def select_1():
    """Top 5 students by average grade across all subjects."""
    session = get_session()
    try:
        result = (
            session.query(Student.name, func.avg(Grade.grade).label("avg_grade"))
            .join(Grade, Grade.student_id == Student.id)
            .group_by(Student.id, Student.name)
            .order_by(desc("avg_grade"))
            .limit(5)
            .all()
        )
        return result
    finally:
        session.close()


def select_2(subject_id: int):
    """Student with the highest average grade for a specific subject."""
    session = get_session()
    try:
        result = (
            session.query(Student.name, func.avg(Grade.grade).label("avg_grade"))
            .join(Grade, Grade.student_id == Student.id)
            .filter(Grade.subject_id == subject_id)
            .group_by(Student.id, Student.name)
            .order_by(desc("avg_grade"))
            .first()
        )
        return result
    finally:
        session.close()


def select_3(subject_id: int):
    """Average grade per group for a specific subject."""
    session = get_session()
    try:
        result = (
            session.query(Group.name, func.avg(Grade.grade).label("avg_grade"))
            .join(Student, Student.group_id == Group.id)
            .join(Grade, Grade.student_id == Student.id)
            .filter(Grade.subject_id == subject_id)
            .group_by(Group.id, Group.name)
            .all()
        )
        return result
    finally:
        session.close()


def select_4():
    """Overall average grade across the entire grades table."""
    session = get_session()
    try:
        result = session.query(func.avg(Grade.grade).label("overall_avg")).scalar()
        return result
    finally:
        session.close()


def select_5(teacher_id: int):
    """All courses taught by a specific teacher."""
    session = get_session()
    try:
        result = (
            session.query(Subject.name)
            .filter(Subject.teacher_id == teacher_id)
            .all()
        )
        return result
    finally:
        session.close()


def select_6(group_id: int):
    """List of students in a specific group."""
    session = get_session()
    try:
        result = (
            session.query(Student.name)
            .filter(Student.group_id == group_id)
            .order_by(Student.name)
            .all()
        )
        return result
    finally:
        session.close()


def select_7(group_id: int, subject_id: int):
    """Grades of students in a specific group for a specific subject."""
    session = get_session()
    try:
        result = (
            session.query(Student.name, Grade.grade, Grade.date_received)
            .join(Grade, Grade.student_id == Student.id)
            .filter(Student.group_id == group_id, Grade.subject_id == subject_id)
            .order_by(Student.name, Grade.date_received)
            .all()
        )
        return result
    finally:
        session.close()


def select_8(teacher_id: int):
    """Average grade a specific teacher gives across their subjects."""
    session = get_session()
    try:
        result = (
            session.query(func.avg(Grade.grade).label("avg_grade"))
            .join(Subject, Subject.id == Grade.subject_id)
            .filter(Subject.teacher_id == teacher_id)
            .scalar()
        )
        return result
    finally:
        session.close()


def select_9(student_id: int):
    """List of courses attended by a specific student."""
    session = get_session()
    try:
        result = (
            session.query(Subject.name)
            .join(Grade, Grade.subject_id == Subject.id)
            .filter(Grade.student_id == student_id)
            .distinct()
            .all()
        )
        return result
    finally:
        session.close()


def select_10(student_id: int, teacher_id: int):
    """Courses that a specific teacher teaches to a specific student."""
    session = get_session()
    try:
        result = (
            session.query(Subject.name)
            .join(Grade, Grade.subject_id == Subject.id)
            .filter(Grade.student_id == student_id, Subject.teacher_id == teacher_id)
            .distinct()
            .all()
        )
        return result
    finally:
        session.close()


# --- Bonus queries ---

def select_11(teacher_id: int, student_id: int):
    """Average grade a specific teacher gives to a specific student."""
    session = get_session()
    try:
        result = (
            session.query(func.avg(Grade.grade).label("avg_grade"))
            .join(Subject, Subject.id == Grade.subject_id)
            .filter(Subject.teacher_id == teacher_id, Grade.student_id == student_id)
            .scalar()
        )
        return result
    finally:
        session.close()


def select_12(group_id: int, subject_id: int):
    """Grades of students in a specific group for a specific subject on the last lesson date."""
    session = get_session()
    try:
        last_date = (
            session.query(func.max(Grade.date_received))
            .join(Student, Student.id == Grade.student_id)
            .filter(Student.group_id == group_id, Grade.subject_id == subject_id)
            .scalar()
        )
        if last_date is None:
            return []
        result = (
            session.query(Student.name, Grade.grade, Grade.date_received)
            .join(Grade, Grade.student_id == Student.id)
            .filter(
                Student.group_id == group_id,
                Grade.subject_id == subject_id,
                Grade.date_received == last_date,
            )
            .order_by(Student.name)
            .all()
        )
        return result
    finally:
        session.close()


if __name__ == "__main__":
    print("=== select_1: Top 5 students by avg grade ===")
    for row in select_1():
        print(f"  {row.name}: {float(row.avg_grade):.2f}")

    print("\n=== select_2: Best student in subject 1 ===")
    row = select_2(1)
    if row:
        print(f"  {row.name}: {float(row.avg_grade):.2f}")

    print("\n=== select_3: Avg grade per group in subject 1 ===")
    for row in select_3(1):
        print(f"  {row.name}: {float(row.avg_grade):.2f}")

    print("\n=== select_4: Overall avg grade ===")
    print(f"  {float(select_4()):.2f}")

    print("\n=== select_5: Courses by teacher 1 ===")
    for row in select_5(1):
        print(f"  {row.name}")

    print("\n=== select_6: Students in group 1 ===")
    for row in select_6(1):
        print(f"  {row.name}")

    print("\n=== select_7: Grades in group 1, subject 1 ===")
    for row in select_7(1, 1):
        print(f"  {row.name}: {float(row.grade)} ({row.date_received})")

    print("\n=== select_8: Avg grade by teacher 1 ===")
    val = select_8(1)
    print(f"  {float(val):.2f}" if val else "  No data")

    print("\n=== select_9: Courses for student 1 ===")
    for row in select_9(1):
        print(f"  {row.name}")

    print("\n=== select_10: Courses student 1 gets from teacher 1 ===")
    for row in select_10(1, 1):
        print(f"  {row.name}")

    print("\n=== select_11 (bonus): Avg grade teacher 1 gives student 1 ===")
    val = select_11(1, 1)
    print(f"  {float(val):.2f}" if val else "  No data")

    print("\n=== select_12 (bonus): Last lesson grades, group 1, subject 1 ===")
    for row in select_12(1, 1):
        print(f"  {row.name}: {float(row.grade)} ({row.date_received})")
