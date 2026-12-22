class TodoList:
    def __init__(self):
        self.items = []

    def add(self, title: str):
        title = title.strip()
        if not title:
            raise ValueError("待办内容不能为空")
        self.items.append({"title": title, "done": False})

    def list_all(self):
        return list(self.items)

    def complete(self, index: int):
        if index < 0 or index >= len(self.items):
            raise IndexError("编号不存在")
        self.items[index]["done"] = True