import argparse
import json
import os

FILE = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE) as f:
            return json.load(f)
    except:
        return []

def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def add_task(args):
    tasks = load_tasks()
    new_id = len(tasks) + 1
    tasks.append({"id": new_id, "title": args.title, "status": "pending", "due": args.due or ""})
    save_tasks(tasks)
    print(f"Task added: {args.title}")

def list_tasks(args):
    tasks = load_tasks()
    if args.status:
        tasks = [t for t in tasks if t["status"] == args.status]
    if args.due:
        tasks = [t for t in tasks if t["due"] == args.due]
    if not tasks:
        print("No tasks found!")
        return
    for t in tasks:
        print(f"{t['id']}. {t['title']} - {t['status']} - Due: {t['due']}")

def done_task(args):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == args.id:
            t["status"] = "done"
            save_tasks(tasks)
            print(f"Task {args.id} marked as done!")
            return
    print("Task not found!")

def delete_task(args):
    tasks = load_tasks()
    new = [t for t in tasks if t["id"] != args.id]
    save_tasks(new)
    print(f"Task {args.id} deleted!")

parser = argparse.ArgumentParser()
sub = parser.add_subparsers(dest="command")

p_add = sub.add_parser("add")
p_add.add_argument("title")
p_add.add_argument("--due", default="")
p_add.set_defaults(func=add_task)

p_list = sub.add_parser("list")
p_list.add_argument("--status", default="")
p_list.add_argument("--due", default="")
p_list.set_defaults(func=list_tasks)

p_done = sub.add_parser("done")
p_done.add_argument("id", type=int)
p_done.set_defaults(func=done_task)

p_del = sub.add_parser("delete")
p_del.add_argument("id", type=int)
p_del.set_defaults(func=delete_task)

args = parser.parse_args()
if hasattr(args, "func"):
    args.func(args)
else:
    parser.print_help()
