"""CLI CRUD interface for the university database.

Usage examples:
  py main.py -a create -m Teacher -n "Boris Jonson"
  py main.py -a list   -m Teacher
  py main.py -a update -m Teacher --id 3 -n "Andry Bezos"
  py main.py -a remove -m Teacher --id 3

  py main.py -a create -m Group -n "AD-104"
  py main.py -a create -m Student -n "John Doe" --group_id 1
  py main.py -a create -m Subject -n "Physics" --teacher_id 2
"""
import argparse
import sys

from database import get_session
from models import Group, Teacher, Subject, Student

MODEL_MAP = {
    "Group": Group,
    "Teacher": Teacher,
    "Subject": Subject,
    "Student": Student,
}


def do_create(session, model_cls, args):
    kwargs = {"name": args.name}
    if model_cls is Subject and args.teacher_id is not None:
        kwargs["teacher_id"] = args.teacher_id
    if model_cls is Student and args.group_id is not None:
        kwargs["group_id"] = args.group_id
    obj = model_cls(**kwargs)
    session.add(obj)
    session.commit()
    session.refresh(obj)
    print(f"Created {model_cls.__name__} id={obj.id} name='{obj.name}'")


def do_list(session, model_cls):
    rows = session.query(model_cls).order_by(model_cls.id).all()
    if not rows:
        print(f"No {model_cls.__name__} records found.")
        return
    for row in rows:
        extra = ""
        if hasattr(row, "teacher_id"):
            extra = f"  teacher_id={row.teacher_id}"
        if hasattr(row, "group_id"):
            extra = f"  group_id={row.group_id}"
        print(f"  id={row.id}  name='{row.name}'{extra}")


def do_update(session, model_cls, args):
    if args.id is None:
        print("--id is required for update", file=sys.stderr)
        sys.exit(1)
    obj = session.get(model_cls, args.id)
    if obj is None:
        print(f"{model_cls.__name__} id={args.id} not found", file=sys.stderr)
        sys.exit(1)
    if args.name:
        obj.name = args.name
    if model_cls is Subject and args.teacher_id is not None:
        obj.teacher_id = args.teacher_id
    if model_cls is Student and args.group_id is not None:
        obj.group_id = args.group_id
    session.commit()
    print(f"Updated {model_cls.__name__} id={obj.id}")


def do_remove(session, model_cls, args):
    if args.id is None:
        print("--id is required for remove", file=sys.stderr)
        sys.exit(1)
    obj = session.get(model_cls, args.id)
    if obj is None:
        print(f"{model_cls.__name__} id={args.id} not found", file=sys.stderr)
        sys.exit(1)
    session.delete(obj)
    session.commit()
    print(f"Removed {model_cls.__name__} id={args.id}")


def main():
    parser = argparse.ArgumentParser(description="University DB CLI")
    parser.add_argument("-a", "--action", required=True,
                        choices=["create", "list", "update", "remove"],
                        help="CRUD action to perform")
    parser.add_argument("-m", "--model", required=True,
                        choices=list(MODEL_MAP.keys()),
                        help="Model to operate on")
    parser.add_argument("-n", "--name", help="Name field value")
    parser.add_argument("--id", type=int, help="Record ID (for update/remove)")
    parser.add_argument("--teacher_id", type=int, help="Teacher ID (for Subject)")
    parser.add_argument("--group_id", type=int, help="Group ID (for Student)")

    args = parser.parse_args()
    model_cls = MODEL_MAP[args.model]
    session = get_session()

    try:
        if args.action == "create":
            if not args.name:
                parser.error("-n/--name is required for create")
            do_create(session, model_cls, args)
        elif args.action == "list":
            do_list(session, model_cls)
        elif args.action == "update":
            do_update(session, model_cls, args)
        elif args.action == "remove":
            do_remove(session, model_cls, args)
    finally:
        session.close()


if __name__ == "__main__":
    main()
