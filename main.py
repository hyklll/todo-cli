"""命令行待办小工具：添加 / 列出 / 完成待办。

用法：
    python main.py add "买牛奶"
    python main.py list
    python main.py done 1
待办保存在同目录下的 todos.json 中。
"""
import json
import os
import sys

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "todos.json")


def load():
    if os.path.exists(FILE):
        with open(FILE, encoding="utf-8") as f:
            return json.load(f)
    return []


def save(todos):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


def add(text):
    todos = load()
    todos.append({"text": text, "done": False})
    save(todos)
    print(f"已添加：{text}")


def list_todos():
    todos = load()
    if not todos:
        print("暂无待办")
        return
    for i, t in enumerate(todos, 1):
        mark = "x" if t["done"] else " "
        print(f"{i}. [{mark}] {t['text']}")


def done(index):
    todos = load()
    if 1 <= index <= len(todos):
        todos[index - 1]["done"] = True
        save(todos)
        print(f"已完成：{todos[index - 1]['text']}")
    else:
        print("编号不存在")


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
    elif args[0] == "add" and len(args) > 1:
        add(" ".join(args[1:]))
    elif args[0] == "list":
        list_todos()
    elif args[0] == "done" and len(args) > 1 and args[1].isdigit():
        done(int(args[1]))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
