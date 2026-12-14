import os

class TodoItem:
    """单条待办事项的类，负责数据的封装和格式化"""

    def __init__(self, todo_id, status, priority, content):
        # 初始化一条待办事项的各项属性
        self.todo_id = todo_id  # ID（字符串）
        self.status = status  # 状态（Todo 或 Done）
        self.priority = priority  # 优先级（高、中、低）
        self.content = content  # 具体内容

    @classmethod
    def from_line(cls, line):
        """类方法：从文件读取的一行字符串中解析出 TodoItem 对象"""
        # 使用 maxsplit=3 保证只切分前三个空格，第四个部分（内容）保留原本的所有空格
        parts = line.strip().split(maxsplit=3)
        if len(parts) != 4:
            return None  # 如果格式不对（不是4个部分），返回 None，避免程序崩溃
        # 将切分出来的四个部分作为参数，实例化对象并返回
        return cls(parts[0], parts[1], parts[2], parts[3])

    def to_line(self):
        """将 TodoItem 对象转换拼装成用空格分隔的字符串，以便写入文件"""
        return "{} {} {} {}".format(
            self.todo_id, self.status, self.priority, self.content
        )

    def __str__(self):
        """当直接打印该对象时，自动调用该方法，返回格式化后的字符串"""
        return self.to_line()

class TodoManager:
    """待办事项管理器，负责文件读写和业务逻辑操作，全部使用类方法"""

    filepath = "todo.txt"  # 类属性：文件路径
    header = "ID 状态 优先级 内容"  # 类属性：文件表头

    @classmethod
    def load(cls):
        """类方法：从文件读取所有待办事项"""
        # 判断文件是否存在，如果不存在则给出提示并返回空列表
        if not os.path.exists(cls.filepath):
            print("文件 {} 不存在，将创建新文件。".format(cls.filepath))
            return []

        # 以 utf-8 编码打开文件，防止中文乱码
        with open(cls.filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()  # 读取所有行，得到一个列表

        items = []
        # 使用切片 [1:] 跳过第一行（表头），遍历剩下的每一行
        for line in lines[1:]:
            item = TodoItem.from_line(line)  # 调用 TodoItem 的类方法进行解析
            if item is not None:
                items.append(item)  # 将解析成功的对象加入列表
        return items

    @classmethod
    def save(cls, items):
        """类方法：将待办事项列表写回文件"""
        # 以“w”模式（覆盖写入）打开文件，编码为 utf-8
        with open(cls.filepath, "w", encoding="utf-8") as f:
            f.write(cls.header + "\n")  # 先写入表头并换行
            for item in items:
                f.write(item.to_line() + "\n")  # 遍历列表，将每个对象转为字符串写入并换行

    @classmethod
    def count_todos(cls):
        """类方法：统计所有待办事项（包括 Todo 和 Done 的数量）"""
        items = cls.load()  # 先读取所有数据

        # 使用列表推导式，筛选出状态为 "Todo" 和 "Done" 的事项
        todo_items = [it for it in items if it.status == "Todo"]
        done_items = [it for it in items if it.status == "Done"]

        # 打印统计结果
        print("待办事项（Todo）数量：{}".format(len(todo_items)))
        print("已完成（Done）数量：{}".format(len(done_items)))
        print("全部事项数量：{}".format(len(items)))

        # 如果存在待办事项，遍历并打印详细列表
        if todo_items:
            print("待办事项列表：")
            for it in todo_items:
                print("  {}".format(it))
        return len(todo_items)  # 返回待办事项的数量

    @classmethod
    def add_todo(cls, content, priority="中", status="Todo"):
        """类方法：添加新的待办事项，自动分配递增 ID"""
        items = cls.load()  # 先读取现有数据

        # 判断现有数据是否为空，从而决定新 ID 的值
        if items:
            # 找到现有所有 ID 中最大的一个，将其转为整数后加 1
            new_id = max(int(it.todo_id) for it in items) + 1
        else:
            new_id = 1  # 如果文件为空，新 ID 从 1 开始

        # 实例化新对象（ID 需转为字符串以保持格式统一）
        new_item = TodoItem(str(new_id), status, priority, content)
        items.append(new_item)  # 将新事项追加到列表中
        cls.save(items)  # 保存回文件
        print("已添加待办事项：{}".format(new_item))
        return new_item

    @classmethod
    def modify_todo(cls, todo_id, status=None, priority=None, content=None):
        """类方法：修改待办事项，支持只修改部分字段"""
        items = cls.load()  # 先读取现有数据
        target = None  # 用于存放找到的目标对象

        # 遍历列表，查找 ID 匹配的项（将两者都转为 str 比较，防止类型不一致报错）
        for it in items:
            if str(it.todo_id) == str(todo_id):
                target = it
                break

        # 如果没找到目标 ID，提示并返回 False
        if target is None:
            print("未找到 ID 为 {} 的待办事项。".format(todo_id))
            return False

        # 判断传入了哪些参数（不为 None 说明需要修改），并更新对应的属性
        if status is not None:
            target.status = status
        if priority is not None:
            target.priority = priority
        if content is not None:
            target.content = content

        cls.save(items)  # 将修改后的列表保存回文件
        print("已修改待办事项：{}".format(target))
        return True

print("1. 统计所有待办事项")
# 调用类方法进行统计
TodoManager.count_todos()

print("2. 添加新的待办事项")
# 调用类方法添加两条新事项
TodoManager.add_todo("整理房间", priority="低")
TodoManager.add_todo("复习数学", priority="高")

print("3. 修改待办事项")
# 修改 ID 为 3 的事项，将其状态改为 Done
TodoManager.modify_todo(3, status="Done")
# 修改 ID 为 11 的事项，将其优先级改为 高，内容改为 学习 Python
TodoManager.modify_todo(11, priority="高", content="学习 Python")

print("修改后再次统计")
# 再次统计，查看修改和添加后的结果
TodoManager.count_todos()