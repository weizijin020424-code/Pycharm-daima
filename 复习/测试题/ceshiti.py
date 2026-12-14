"""
# 一、课题：校园图书借阅管理系统（控制台版）
# 背景
# 学校图书馆需要一个简易程序管理图书和借阅，数据保存在本地 JSON 文件中。
# 二、功能需求
# 必做（核心 6 条）
# 添加图书：输入 ISBN、书名、作者、数量；ISBN 重复要提示
# 查询图书：按书名或作者模糊查询，列出结果
# 注册读者：输入读者ID、姓名、班级；ID 重复要提示
# 借书：校验读者存在、图书存在、库存 > 0，通过则库存 -1，记录借阅
# 还书：校验该读者确实借了这本书且未还，通过则库存 +1，标记已还
# 数据保存/加载：程序启动读 data.json，退出时写回；文件不存在时用空数据启动，不能崩溃
# 选做（加分，任选）
# 删除图书（有未还借阅时禁止）
# 逾期计算（借期 30 天，逾期显示天数和罚金）
# 借阅记录查询（按读者ID列出所有借阅）
# 借阅排行榜（借阅次数 Top5）
# 把数据用类重新组织（Book、Reader 类）
# 输入非法时循环提示（如数量输入字母）
data = {
    "books": {
        "111": {"title": "Python编程", "author": "张三", "total": 3, "stock": 3}
    },
    "readers": {
        "R001": {"name": "李四", "class_name": "计科2301"}
    },
    "records": [
        {"reader_id": "R001", "isbn": "111", "borrow_date": "2024-05-01", "returned": False}
    ]
}
"""

import json,os,datetime

data = \
{
    "books": {},
    "readers": {},
    "records": []
}
FILE_NAME = "data.json"

# ================= 辅助工具函数 =================
def save_data():
    with open(FILE_NAME, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    print("数据已保存。")

def load_data():
    """加载数据"""
    global data
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print("数据加载成功！")
        except:
            print("数据文件损坏，使用空数据启动。")
    else:
        print("未找到数据文件，使用空数据启动。")

def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("输入有误，请输入纯数字！")

# ================= 核心功能 =================
def add_book():
    isbn = input("请输入ISBN: ").strip()
    if isbn in data["books"]:
        print("提示：该ISBN已存在！")
        return
    title = input("书名: ")
    author = input("作者: ")
    total = get_int("数量: ")

    data["books"][isbn] = {"title": title, "author": author, "total": total, "stock": total}
    print("添加成功！")

def search_book():
    keyword = input("输入书名或作者关键字: ")
    found = False
    for isbn, book in data["books"].items():
        if keyword in book["title"] or keyword in book["author"]:
            print(f"[{isbn}] {book['title']} - 作者:{book['author']} - 库存:{book['stock']}/{book['total']}")
            found = True
    if not found:
        print("未找到相关图书。")

def register_reader():
    rid = input("读者ID: ").strip()
    if rid in data["readers"]:
        print("提示：该读者ID已存在！")
        return
    name = input("姓名: ")
    cls = input("班级: ")
    data["readers"][rid] = {"name": name, "class_name": cls}
    print("注册成功！")

def borrow_book():
    rid = input("读者ID: ")
    isbn = input("图书ISBN: ")

    if rid not in data["readers"]:
        print("读者不存在！");
        return
    if isbn not in data["books"]:
        print("图书不存在！");
        return
    if data["books"][isbn]["stock"] <= 0:
        print("图书库存不足！");
        return
    for r in data["records"]:
        if r["reader_id"] == rid and r["isbn"] == isbn and not r["returned"]:
            print("您已借过此书且未还！");
            return

    data["books"][isbn]["stock"] -= 1
    today = datetime.date.today().strftime("%Y-%m-%d")
    data["records"].append({
        "reader_id": rid, "isbn": isbn, "borrow_date": today, "returned": False
    })
    print(f"借阅成功！借书日期：{today}")

def return_book():
    rid = input("读者ID: ")
    isbn = input("图书ISBN: ")
    for r in data["records"]:
        if r["reader_id"] == rid and r["isbn"] == isbn and not r["returned"]:
            r["returned"] = True
            r["return_date"] = datetime.date.today().strftime("%Y-%m-%d")
            data["books"][isbn]["stock"] += 1

            b_date = datetime.datetime.strptime(r["borrow_date"], "%Y-%m-%d").date()
            today = datetime.date.today()
            days = (today - b_date).days
            print("还书成功！")
            if days > 30:
                print(f"⚠️ 逾期 {days - 30} 天，需交罚金：{(days - 30) * 0.5} 元")
            return
    print("未找到未归还的借阅记录！")

# ================= 选做功能 =================
def delete_book():
    isbn = input("要删除的ISBN: ")
    if isbn not in data["books"]:
        print("图书不存在！");
        return
    for r in data["records"]:
        if r["isbn"] == isbn and not r["returned"]:
            print("该书有未还记录，禁止删除！");
            return

    del data["books"][isbn]
    print("删除成功！")

def query_records():
    rid = input("查询的读者ID: ")
    print(f"\n--- 读者 {rid} 的记录 ---")
    for r in data["records"]:
        if r["reader_id"] == rid:
            status = "已还" if r["returned"] else "未还"
            title = data["books"].get(r["isbn"], {}).get("title", "未知")
            print(f"书:{title} | 借:{r['borrow_date']} | 状态:{status}")

# 修改部分：不用Counter，用普通字典和排序
def borrow_ranking():
    if not data["records"]:
        print("暂无借阅记录！")
        return

    # 1. 手动统计借阅次数
    counts = {}  # 用来存：{isbn: 次数}
    for r in data["records"]:
        isbn = r["isbn"]
        if isbn in counts:
            counts[isbn] += 1
        else:
            counts[isbn] = 1

    sorted_books = sorted(counts.items(), key=lambda x: x[1], reverse=True)

    # 3. 打印前 5 名
    print("\n--- 借阅排行榜Top5 ---")
    for i in range(min(5, len(sorted_books))):
        isbn = sorted_books[i][0]
        count = sorted_books[i][1]
        title = data["books"].get(isbn, {}).get("title", "未知")
        print(f"{i + 1}. {title} (借阅 {count} 次)")

# ================= 主菜单 =================
def main():
    load_data()
    while True:
        print("\n" + "=" * 20)
        print("1.添加图书  2.查询图书  3.注册读者")
        print("4.借书      5.还书      6.删除图书")
        print("7.查记录    8.排行榜    0.退出")
        print("=" * 20)
        choice = input("请选择: ")

        if choice == '1':
            add_book()
        elif choice == '2':
            search_book()
        elif choice == '3':
            register_reader()
        elif choice == '4':
            borrow_book()
        elif choice == '5':
            return_book()
        elif choice == '6':
            delete_book()
        elif choice == '7':
            query_records()
        elif choice == '8':
            borrow_ranking()
        elif choice == '0':
            save_data()
            print("再见！")
            break
        else:
            print("输入无效，请重新选择。")


if __name__ == "__main__":
    main()





























