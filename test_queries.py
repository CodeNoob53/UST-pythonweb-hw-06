"""
Integration tests against the real database.
Requires a running PostgreSQL with seeded data (run seed.py first).
"""
import pytest
from my_select import (
    select_1, select_2, select_3, select_4,
    select_5, select_6, select_7, select_8,
    select_9, select_10, select_11, select_12,
)
from database import get_session
from models import Teacher, Subject, Group, Student


@pytest.fixture(scope="session")
def ids():
    """Fetch real IDs from DB once for the whole test session."""
    session = get_session()
    try:
        teacher = session.query(Teacher).first()
        subject = session.query(Subject).first()
        group = session.query(Group).first()
        student = session.query(Student).first()
        return {
            "teacher_id": teacher.id,
            "subject_id": subject.id,
            "group_id": group.id,
            "student_id": student.id,
        }
    finally:
        session.close()


# --- select_1 ---

def test_select_1_returns_five_or_fewer():
    result = select_1()
    assert len(result) <= 5

def test_select_1_returns_at_least_one():
    result = select_1()
    assert len(result) >= 1

def test_select_1_sorted_descending():
    result = select_1()
    grades = [float(r.avg_grade) for r in result]
    assert grades == sorted(grades, reverse=True)

def test_select_1_has_name_and_avg():
    result = select_1()
    for row in result:
        assert row.name
        assert 0 <= float(row.avg_grade) <= 5


# --- select_2 ---

def test_select_2_returns_result(ids):
    result = select_2(ids["subject_id"])
    assert result is not None

def test_select_2_has_name_and_grade(ids):
    result = select_2(ids["subject_id"])
    assert result.name
    assert 0 <= float(result.avg_grade) <= 5

def test_select_2_none_for_missing_subject():
    result = select_2(999999)
    assert result is None


# --- select_3 ---

def test_select_3_returns_list(ids):
    result = select_3(ids["subject_id"])
    assert isinstance(result, list)
    assert len(result) >= 1

def test_select_3_grades_in_range(ids):
    for row in select_3(ids["subject_id"]):
        assert 0 <= float(row.avg_grade) <= 5

def test_select_3_empty_for_missing_subject():
    assert select_3(999999) == []


# --- select_4 ---

def test_select_4_returns_float():
    result = select_4()
    assert result is not None
    assert 0 <= float(result) <= 5


# --- select_5 ---

def test_select_5_returns_list(ids):
    result = select_5(ids["teacher_id"])
    assert isinstance(result, list)

def test_select_5_subjects_have_names(ids):
    for row in select_5(ids["teacher_id"]):
        assert row.name

def test_select_5_empty_for_missing_teacher():
    assert select_5(999999) == []


# --- select_6 ---

def test_select_6_returns_list(ids):
    result = select_6(ids["group_id"])
    assert isinstance(result, list)
    assert len(result) >= 1

def test_select_6_has_names(ids):
    result = select_6(ids["group_id"])
    for row in result:
        assert row.name

def test_select_6_empty_for_missing_group():
    assert select_6(999999) == []


# --- select_7 ---

def test_select_7_returns_list(ids):
    result = select_7(ids["group_id"], ids["subject_id"])
    assert isinstance(result, list)

def test_select_7_grades_in_range(ids):
    for row in select_7(ids["group_id"], ids["subject_id"]):
        assert 0 <= float(row.grade) <= 5

def test_select_7_has_date(ids):
    result = select_7(ids["group_id"], ids["subject_id"])
    for row in result:
        assert row.date_received is not None


# --- select_8 ---

def test_select_8_returns_value(ids):
    result = select_8(ids["teacher_id"])
    assert result is not None
    assert 0 <= float(result) <= 5

def test_select_8_none_for_missing_teacher():
    assert select_8(999999) is None


# --- select_9 ---

def test_select_9_returns_list(ids):
    result = select_9(ids["student_id"])
    assert isinstance(result, list)
    assert len(result) >= 1

def test_select_9_no_duplicates(ids):
    result = select_9(ids["student_id"])
    names = [r.name for r in result]
    assert len(names) == len(set(names))

def test_select_9_empty_for_missing_student():
    assert select_9(999999) == []


# --- select_10 ---

def test_select_10_returns_list(ids):
    result = select_10(ids["student_id"], ids["teacher_id"])
    assert isinstance(result, list)

def test_select_10_no_duplicates(ids):
    result = select_10(ids["student_id"], ids["teacher_id"])
    names = [r.name for r in result]
    assert len(names) == len(set(names))


# --- select_11 (bonus) ---

def test_select_11_returns_value_or_none(ids):
    result = select_11(ids["teacher_id"], ids["student_id"])
    if result is not None:
        assert 0 <= float(result) <= 5


# --- select_12 (bonus) ---

def test_select_12_returns_list(ids):
    result = select_12(ids["group_id"], ids["subject_id"])
    assert isinstance(result, list)

def test_select_12_all_same_date(ids):
    result = select_12(ids["group_id"], ids["subject_id"])
    if len(result) > 1:
        dates = {row.date_received for row in result}
        assert len(dates) == 1
