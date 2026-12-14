class GradeReport:
    def __init__(self, students):
        # 接收传入的学生数据列表，每个元素是一个代表学生的字典
        self.students = students
        # 定义需要统计的科目列表，方便后续遍历
        self.subjects = ["语文", "数学", "英语"]

    # ================= 第1题：计算每个学生的总分和平均分 =================
    def calc_student_total_and_avg(self):
        # 遍历传入的每一个学生字典 s
        for s in self.students:
            # sum() 结合生成器表达式：累加该学生语数英三科的成绩
            s["总分"] = sum(s[sub] for sub in self.subjects)
            # 计算平均分：总分除以科目数量（3），使用 round() 保留两位小数
            s["平均分"] = round(s["总分"] / len(self.subjects), 2)
        # 返回处理后的学生列表（虽然是在原字典上修改，但返回更符合规范）
        return self.students

    # ================= 第2题：按总分从高到低排名 =================
    def rank_by_total(self):
        # 排名之前，先调用第1题的方法，确保每个学生字典里都已经计算出了“总分”
        self.calc_student_total_and_avg()

        # 使用 sorted() 进行排序。
        # key=lambda s: -s["总分"] 的含义：以每个学生的总分为排序依据，前面的负号代表“降序”（从高到低）
        ranked = sorted(self.students, key=lambda s: -s["总分"])

        last_total = None  # 用于记录上一个学生的总分，初始为空
        last_rank = 0  # 用于记录当前的排名，初始为0

        # enumerate(ranked, start=1)：遍历排好序的列表，同时生成从 1 开始的序号 i
        for i, s in enumerate(ranked, start=1):
            # 如果当前学生的总分不等于上一个学生的总分，说明不是同分
            if s["总分"] != last_total:
                last_rank = i  # 排名更新为当前的序号 i
                last_total = s["总分"]  # 更新记录的总分

            # 将确定好的排名写入该学生的字典中
            s["排名"] = last_rank

        # 返回带有“排名”字段且已按总分降序排列的列表
        return ranked

    # ================= 第3题：计算各科平均分 =================
    def calc_subject_avg(self):
        # 获取学生总人数，用于计算平均分
        n = len(self.students)

        # 使用字典推导式，生成一个格式为 {"语文": 85.5, "数学": 86.85, "英语": 87.25} 的字典
        return {
            # 遍历科目列表，计算某一科目所有学生的总分，除以人数 n，保留两位小数
            sub: round(sum(s[sub] for s in self.students) / n, 2)
            for sub in self.subjects
        }

    # ================= 第4题：生成成绩报告 =================
    def generate_report(self):
        # 获取排好序且带有排名的学生数据列表
        ranked = self.rank_by_total()
        # 获取各科平均分字典
        subject_avg = self.calc_subject_avg()

        # 创建一个空列表，用来逐行存放最终要输出的文本内容
        lines = []
        lines.append("================ 成绩报告 ================")

        # 格式化表头输出：
        # <6 表示左对齐，占用6个字符宽度；>6 表示右对齐，占用6个字符宽度
        lines.append(f"{'姓名':<6}{'语文':>6}{'数学':>6}{'英语':>6}{'总分':>6}{'平均分':>8}{'排名':>6}")
        lines.append("-" * 52)  # 打印52个减号作为分隔线

        # 遍历排好序的每一个学生数据
        for s in ranked:
            # 将每个学生的数据格式化为一行字符串
            # >8.2f 表示右对齐占8个字符，且保留2位小数的浮点数格式
            lines.append(
                f"{s['姓名']:<6}{s['语文']:>6}{s['数学']:>6}{s['英语']:>6}"
                f"{s['总分']:>6}{s['平均分']:>8.2f}{s['排名']:>6}"
            )

        lines.append("-" * 52)
        lines.append("各科平均分：")

        # 遍历科目列表，将各科平均分拼接进文本
        for sub in self.subjects:
            lines.append(f"{sub}：{subject_avg[sub]:.2f}")

        # 使用 "\n"（换行符）将列表中的所有字符串连接成一个完整的长字符串，并返回
        return "\n".join(lines)


# ================= 测试数据 =================
data = []
# 假设你的文件名为 studentmessage.txt，且与代码在同一个文件夹下
with open("studentmessage.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()  # 读取所有行

    # 遍历从第二行开始的数据（lines[1:]），跳过第一行表头
    for line in lines[1:]:
        line = line.strip()  # 去掉行末的换行符和空格
        if not line:  # 跳过空行
            continue

        parts = line.split(",")  # 按逗号分割字符串

        # 组装成类需要的字典格式，注意用 int() 将成绩转为整数
        student_dict = {
            "姓名": parts[0],
            "语文": int(parts[1]),
            "数学": int(parts[2]),
            "英语": int(parts[3])
        }
        data.append(student_dict)


# ================= 程序执行入口 =================
# 1. 实例化对象：将读取好的数据传给 GradeReport 类
report = GradeReport(data)

# 2. 调用 generate_report 方法获取完整的报告字符串
report_text = report.generate_report()

# 3. 在控制台打印查看（可选保留）
print(report_text)

# ================= 补充部分：输入到新的 txt 文件 =================
# 定义要创建的新文件名
new_filename = "studentmessage_new.txt"

# 使用 "w" 模式打开文件（如果文件不存在则自动创建，如果存在则覆盖原来的内容）
# 必须加上 encoding="utf-8" 以防止中文写入时乱码
with open(new_filename, "w", encoding="utf-8") as out_file:
    out_file.write(report_text)



