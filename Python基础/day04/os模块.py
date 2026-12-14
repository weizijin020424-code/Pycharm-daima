"""
os模块
新建文件夹：mkdir    删除文件夹：rmdir 只能删除空的文件夹    删除空文件：remove
获取当前文件的绝对路径  os.path.abspath(__file__)
获取当前文件的文件夹名字  os.path.dirname(os.path.abspath(__file__))
获取文件夹下所有文件名 os.listdir 打包成列表
拼接路径  os.path.join
判断文件夹是否存在  os.path.exists
判断是否是文件夹  os.path.isdir
是否是文件
"""
# import os.path
# import os
# os.remove('student/student2.txt')
# print(os.path.isdir('student.txt'))
# print(os.path.isfile('student'))
# file_path = os.path.abspath(__file__)
# dir_path = os.path.dirname(file_path)
# print(dir_path)
# new_file_path = os.path.join(dir_path,'student.txt')
# print(new_file_path)
# file_path = os.path.abspath(__file__)
# dir_path = os.path.dirname(file_path)
# new_path = os.path.join(dir_path,'new_txt')
# with open(new_path,'w',encoding="utf-8") as f:
#     pass



# # ============练习题1===========
# # 1.新建文件夹，student_data
# import os
# if not os.path.exists('student_data'):
#     os.mkdir('student_data')
#
# # 2.在文件夹内新建3个txt文件，分别写入不同学生信息
# with open('student_data/student1.txt', 'w+', encoding='utf-8') as f:
#     f.write('小红\n17\n女\n')
# with open('student_data/student2.txt', 'w+', encoding='utf-8') as f:
#     f.write('小黑\n17\n男\n')
# with open('student_data/student3.txt', 'w+', encoding='utf-8') as f:
#     f.write('小白\n17\n女\n')
#
# # 3.遍历文件夹，读取所有txt文件内容并打印
# all_student = ""
# file_list = os.listdir('student_data')
# for i in file_list:
#     if i == "all_student.txt":
#         continue
#     file_path = os.path.join('student_data', i)
#     with open(file_path, 'r', encoding='utf-8') as f:
#         data = f.read()
#         all_student += data
#
# # 4.将所有学生信息汇总到一个 all_student.tx
# with open('student_data/all_student.txt', 'w+', encoding='utf-8') as f:
#     f.write(all_student)
#
# # 综合写法
# import os
# # os.mkdir('student_data')
# os.chdir(r'D:\python_project\study\day04\student_data')
# path = os.getcwd()
# print(path)
# # with open('three.txt', 'w', encoding="utf-8") as f:
# #     f.write('prq')
# all_student=''
# for file in os.listdir(path):
#     print(file)
#     if file.endswith(".txt"):
#         with open(file, "r", encoding="utf-8") as f:
#             all_student += f.read()
# with open("all_student.txt", "w", encoding="utf-8") as f:
#     f.write(all_student)



"""
练习题2

"""

# ===================== 任务 1：准备数据 =====================
# 新建文件夹 music，在里面创建 5 个 txt 文件，每个文件是一个歌单（流行、摇滚、民谣、电子、古典），
# 每个歌单放 3~5 首歌。格式统一为 歌名-歌手-时长
import os
if not os.path.exists("music"):
    os.mkdir("music")
with open("music/pop.txt", "w", encoding="utf-8") as f:
    f.write("晴天-周杰伦-269\n告白气球-周杰伦-215\n起风了-买辣椒也用券-325\n小幸运-田馥甄-276")
with open("music/rock.txt", "w", encoding="utf-8") as f:
    f.write("倔强-五月天-260\n突然好想你-五月天-295\n光辉岁月-Beyond-320\n海阔天空-Beyond-326")
with open("music/folk.txt", "w", encoding="utf-8") as f:
    f.write("成都-赵雷-328\n南山南-马頔-313\n董小姐-宋冬野-275\n斑马斑马-宋冬野-250")
with open("music/electronic.txt", "w", encoding="utf-8") as f:
    f.write("Faded-Alan Walker-212\nWake Me Up-Avicii-247\nAnimals-Martin Garrix-303\nTitanium-David Guetta-245")
with open("music/classical.txt", "w", encoding="utf-8") as f:
    f.write("月光奏鸣曲-贝多芬-390\n命运交响曲-贝多芬-440\n卡农-帕赫贝尔-280\n四季·春-维瓦尔第-310")

# ===================== 任务 2：扫描并分类 =====================
# 遍历 music 文件夹，读取所有歌单，把所有歌汇总起来，生成一个歌曲字典
song_dict = {}  # 创建总歌曲字典
# 字典结构示例： {"pop": [{"name":"晴天", "singer":"周杰伦", "duration":269}, ...], "rock": [...]}
# os.listdir("music")：列出music文件夹内所有文件和文件夹名称，返回名称列表
for file_name in os.listdir("music"):
    # 判断文件名是否以 .txt 结尾，只读取歌单文本文件，过滤其他无关文件
    if file_name.endswith(".txt"):
        # 字符串切片[:-4]：去掉文件名最后4个字符".txt"，pop.txt → pop，得到歌单名称
        playlist_name = file_name[:-4]
        # os.path.join("music", file_name)：安全拼接文件夹名+文件名，自动适配Windows/Linux路径
        file_path = os.path.join("music", file_name)
        # with open() 打开文件，r代表只读，encoding="utf-8"防止中文乱码
        # with语句特点：代码块结束自动关闭文件，不用手动写close()
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()  # readlines()读取文件所有行，每一行作为列表的一个元素
        song_list = []  # 定义列表，存放当前歌单里面所有歌曲
        # 循环遍历文件读取出来的每一行内容
        for line in lines:
            # strip()：删除字符串首尾的换行符\n、空格、制表符，清理多余空白
            line = line.strip()
            # if not line：判断清理后的字符串是不是空字符串（空行）
            # 空字符串在python中代表False，not False → True，进入if
            if not line:
                continue  # continue：结束本次循环，直接进入下一轮循环，后面代码不执行
            # split("-") 使用短横线 "-" 分割字符串，返回列表，依次赋值给3个变量
            # 例："晴天-周杰伦-269" → ["晴天","周杰伦","269"]
            song_name, singer, dur_str = line.split("-")
            # dur_str是字符串类型，需要int()转为整数，方便后续比较时长大小
            song_list.append({
                "name": song_name,  # 歌名
                "singer": singer,  # 歌手
                "duration": int(dur_str)  # 歌曲时长（秒，整数）
            })
        # 将当前歌单的歌曲列表存入总字典，key是歌单名，value是歌曲列表
        song_dict[playlist_name] = song_list

# ===================== 任务 3：生成统计报告 =====================
total_playlist = len(song_dict)  # len(song_dict) 获取字典key数量，即歌单总数
total_song = 0  # 变量：保存全部歌曲总数，初始值0
singer_stat = {}  # 字典：统计每个歌手有多少首歌，key歌手名，value歌曲数量
max_dur = -1  # 记录最长歌曲时长，初始设为-1（歌曲时长必然大于0）
max_song = None  # 保存时长最长那首歌的完整字典信息
# song_dict.items()：同时取出字典的【歌单名】和【对应歌单的歌曲列表】
for playlist, songs in song_dict.items():
    total_song += len(songs)  # len(songs) 当前歌单歌曲数量，累加到总歌曲数
    # 遍历当前歌单里面每一首歌曲
    for song in songs:
        singer = song["singer"]  # 取出当前歌曲的歌手名字
        # dict.get(键, 默认值)：如果singer在字典里，取出对应数量；不存在则返回0，再加1
        singer_stat[singer] = singer_stat.get(singer, 0) + 1
        # 判断当前歌曲时长，是否大于已经记录的最大时长
        if song["duration"] > max_dur:
            max_dur = song["duration"]  # 更新最长时长
            max_song = song  # 保存这首最长歌曲的全部信息
# -------- 输出统计歌单及歌曲总数 --------
print(f"歌单总数：{total_playlist}")
print(f"全部歌曲总数：{total_song}\n")
# -------- 统计每个歌单的歌曲数量 --------
print("【每个歌单歌曲数量】")
# 再次遍历song_dict，打印每个歌单名字和对应歌曲数量
for p_name, songlist in song_dict.items():
    print(f"{p_name}：{len(songlist)}首")
# -------- 找到歌曲时长最长的歌曲 --------
print("\n【时长最长歌曲】")
print(f"歌名：{max_song['name']}，歌手：{max_song['singer']}，时长：{max_dur}秒")
# -------- 统计每个歌手的歌曲数量 --------
print("\n【歌手歌曲数量统计】")
# 遍历歌手统计字典，打印歌手名和歌曲数量
for singer, count in singer_stat.items():
    print(f"{singer}：{count}首")

# ===================== 任务 4：生成统计报告 =====================
# 判断report文件夹是否存在，不存在就创建
if not os.path.exists("music"):
    os.mkdir("music")
# 拼接文件路径 report/song_report.txt
report_path = os.path.join("music", "song_report.txt")
# 三引号字符串，用来组装报告文本
report_content = f"""=======歌曲统计报告=======
歌单总数：{total_playlist}
全部歌曲总数：{total_song}
【每个歌单歌曲数量】
"""
# 遍历歌单，把每一行文本追加到报告字符串
for p_name, songlist in song_dict.items():
    report_content += f"{p_name}：{len(songlist)}首\n"
# 继续拼接后面内容
report_content += f"""
【时长最长歌曲】
歌名：{max_song['name']}，歌手：{max_song['singer']}，时长：{max_dur}秒
【歌手歌曲数量统计】
"""
# 遍历歌手统计字典，追加歌手信息
for singer, count in singer_stat.items():
    report_content += f"{singer}：{count}首\n"
# w模式写入文件，utf-8防止中文乱码
with open(report_path, "w", encoding="utf-8") as f:
    f.write(report_content)
print("\n✅ 报告已经保存到 report/song_report.txt")


# ===================== 任务 2：扫描并分类 =====================
# 示例版
import os  # 导入操作系统接口模块，主要用于后面的获取文件列表和拼接路径
def get_all_music():
    """
    读取 'music' 文件夹下的所有文本文件，
    解析里面的歌曲信息（歌名、歌手、时长），
    并整理成一个字典返回。
    """
    all_music = {}  # 初始化一个空字典，用来存放所有文件的数据。格式：{文件名: [歌曲字典列表]}
    music_list = os.listdir('music')  # 获取 'music' 文件夹下的所有文件和文件夹的名字，存入列表
    for i in music_list:  # 遍历 'music' 文件夹里的每一个文件名（比如 "周杰伦.txt"）
        list_music = []  # 每次处理新文件前，先准备一个空列表，用来存这个文件里的所有歌曲
        if i == "统计报告":  # 如果当前文件名刚好叫 "统计报告"
            continue  # 跳过它，不处理，直接进入下一个文件的循环
        path = os.path.join('music', i)  # 把文件夹名和文件名拼起来，形成完整路径（如 'music/周杰伦.txt'）
        with open(path, 'r', encoding='utf-8') as f:  # 以只读模式('r')和utf-8编码打开文件，with会自动帮我们关闭文件
            for line in f:  # 逐行读取文件里的内容
                # ================= 修改部分开始 =================
                line = line.strip()  # 去掉每一行开头和结尾的空格、换行符（\n），防止数据带尾巴
                if not line:  # 如果去掉空白后，这一行是空的（比如文件里有多余的空行）
                    continue  # 直接跳过空行，继续看下一行，防止程序报错
                parts = line.split('-')  # 把这一行按照英文连字符 '-' 切开，得到包含各部分的列表
                # 比如 "告白气球-周杰伦-03:35" 会变成 ['告白气球', '周杰伦', '03:35']
                if len(parts) == 3:  # 判断切分后是不是刚好3个部分（歌名、歌手、时长）
                    name, player, length = parts  # 如果是3个，就分别赋值给这三个变量
                    # 组装成一个字典，追加到当前文件的歌曲列表 list_music 中
                    list_music.append({'歌名': name, '歌手': player, '歌曲时长': length})
                else:
                    # 如果切分出来不是3个（比如歌名里本身就带了 '-'，或者数据缺失），
                    # 就打印警告，并跳过这一行，防止程序直接崩溃（比如报 ValueError: too many values to unpack）
                    print(f"⚠️ 文件 {i} 中的格式错误，跳过该行: {line}")
                # ================= 修改部分结束 =================
        # 把当前文件名去掉扩展名（例如 "周杰伦.txt" 的 split(".")[0] 会得到 "周杰伦"）作为字典的键
        # 把刚才收集到的 list_music 歌曲列表作为值，存入总字典 all_music
        all_music[i.split(".")[0]] = list_music
    return all_music  # 所有文件都处理完后，返回整理好的总字典
all_music = get_all_music()  # 调用函数，开始执行，把结果赋值给 all_music 变量
print(all_music)