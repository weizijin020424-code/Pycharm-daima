# -*- coding: utf-8 -*-
"""
奇幻文字RPG —— 可视化单文件版 (Tkinter)
========================================
直接运行本文件即可开始游戏：   python 本文件.py
本文件已把三部分合并在一起，不依赖任何其它 .py 文件：
    1) 游戏数据表  ：场景 / 怪物 / 道具 / 服装 / 伙伴 / 女主 / NPC / 技能
    2) 数值与逻辑  ：属性计算、升级、任务检测、存档等
    3) 图形界面    ：Tkinter 窗口、状态栏、战斗界面、各种面板
可选：安装 Pillow 后，探索页会显示每个场景的渐变横幅插画
      pip install Pillow
      （没安装也能正常运行，只是不显示横幅）
"""
# ========================================================================
#            第一部分：游戏数据 与 数值逻辑
# ========================================================================
import random
import time
import json
import os
import sys
# 保证在 GBK 等非 UTF-8 控制台/重定向环境下，emoji 与中文不会导致崩溃
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass
# 慢速打印工具函数
def print_slow(text, delay=0.03):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(delay)
    print()
# ===================== 伙伴定义【A伙伴MP、伙伴技能 + 好感对话】 =====================
companion_def = {
    "toren": {"name":"托伦","race":"矮人","role":"锻造师","base_hp":70,"current_hp":70,"base_atk":12,"base_def":10,"base_mp":40,"current_mp":40,"recruit_quest":"cave_iron","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"forge_strike","level":1,"exp":0,
    "dialog_low":["矿石是好东西，只要有材料，我就能打造强力装备。","别担心，我的锤子很可靠。"],
    "dialog_mid":["和你冒险很有意思，很久没有离开工坊到处走了。","如果你找到矿石，随时可以找我锻造。"],
    "dialog_high":["你是值得信赖的伙伴，我的锻造技艺，只为你而施展。","当年我离开故乡，就是想寻找能托付信任的冒险者。"]},
    "vino": {"name":"薇诺","race":"半兽人","role":"斥候","base_hp":65,"current_hp":65,"base_atk":14,"base_def":6,"base_mp":30,"current_mp":30,"recruit_quest":"forest_hunt","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"quick_shot","level":1,"exp":0,
    "dialog_low":["森林里的动静，都逃不过我的眼睛。","小心灌木丛，里面常有野兽埋伏。"],
    "dialog_mid":["跟着你旅行，比独自狩猎有趣多了。","我可以提前探查前方危险。"],
    "dialog_high":["我愿意一直跟着你，无论你去往何方。狩猎，守护你。"]},
    "mor": {"name":"莫尔","race":"亡灵","role":"死灵学者","base_hp":55,"current_hp":55,"base_atk":16,"base_def":4,"base_mp":60,"current_mp":60,"recruit_quest":"ghost_library","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"shadow_bolt","level":1,"exp":0,
    "dialog_low":["死亡并非终点，只是另一种存在。","别害怕我的形态，我不会伤害同伴。"],
    "dialog_mid":["你并不惧怕亡灵，这很难得。我愿意分享古老知识。","遗迹里藏着大量失落的魔法书。"],
    "dialog_high":["漫长岁月中，我第一次遇见愿意接纳我的人。我将暗影之力借你使用。"]},
    "fia": {"name":"菲雅","race":"海精灵","role":"水系法师","base_hp":50,"current_hp":50,"base_atk":18,"base_def":3,"base_mp":70,"current_mp":70,"recruit_quest":"river_spirit","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"water_spike","level":1,"exp":0,
    "dialog_low":["水流可以治愈，也可以摧毁敌人。","水源被污染，水里生灵会受苦。"],
    "dialog_mid":["每当看见清澈溪水，我就想起故乡的海洋。","月光花的力量可以净化污浊泉水。"],
    "dialog_high":["你守护自然的心意打动了我，大海的力量，与你同在。"]},
    "karen": {"name":"卡伦","race":"龙裔","role":"战士","base_hp":90,"current_hp":90,"base_atk":20,"base_def":12,"base_mp":35,"current_mp":35,"recruit_quest":"dragon_egg","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"dragon_fury","level":1,"exp":0,
    "dialog_low":["龙血在我体内流淌，战斗时不要低估我。","魔王的黑暗力量腐蚀大地。"],
    "dialog_mid":["我一直在寻找龙族遗留的蛋，希望拯救同族。","战场上我会挡在你的身前。"],
    "dialog_high":["我承认你的勇气，我愿将龙裔的力量与你并肩作战。"]},
    "lulu": {"name":"露露","race":"半身人","role":"盗贼","base_hp":45,"current_hp":45,"base_atk":13,"base_def":5,"base_mp":45,"current_mp":45,"recruit_quest":"treasure_box","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"backstab","level":1,"exp":0,
    "dialog_low":["锁具、陷阱，我都很熟悉。宝箱里往往藏惊喜。","不要随便相信陌生人。"],
    "dialog_mid":["以前我只为财宝行动，但现在，跟着你不仅仅为宝物。","我可以悄悄绕过敌人探查情报。"],
    "dialog_high":["你没有因为我的出身轻视我，我愿意为你潜入任何危险之地。"]},
    "thern": {"name":"瑟恩","race":"树人","role":"德鲁伊","base_hp":95,"current_hp":95,"base_atk":11,"base_def":14,"base_mp":55,"current_mp":55,"recruit_quest":"save_tree","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"nature_heal","level":1,"exp":0,
    "dialog_low":["树木拥有记忆，大地会诉说秘密。","森林受伤，万物都会凋零。"],
    "dialog_mid":["每一朵花，每一棵草，都是自然馈赠。","我可以治愈伙伴身上的伤势。"],
    "dialog_high":["你爱护生灵的心，大地都看在眼里。自然之力庇护你的旅途。"]},
    "hill": {"name":"希尔","race":"暗夜精灵","role":"刺客","base_hp":48,"current_hp":48,"base_atk":22,"base_def":4,"base_mp":40,"current_mp":40,"recruit_quest":"night_assassin","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"shadow_slash","level":1,"exp":0,
    "dialog_low":["阴影是我的领域，敌人看不见我。","黑暗之中危机四伏。"],
    "dialog_mid":["我厌倦了无休止的刺杀任务。和你旅行，是新的开始。","我可以一击重创敌人。"],
    "dialog_high":["你给了我脱离暗影的机会。只要你下令，暗影之刃为你出鞘。"]},
    "grot": {"name":"格罗特","race":"巨人","role":"守护者","base_hp":130,"current_hp":130,"base_atk":16,"base_def":18,"base_mp":25,"current_mp":25,"recruit_quest":"giant_trap","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"ground_slam","level":1,"exp":0,
    "dialog_low":["我力气很大，我可以保护同伴。","陷阱很危险，要小心脚下。"],
    "dialog_mid":["我曾经掉入猎人陷阱，幸好有人救了我。","战斗我站最前面。"],
    "dialog_high":["你救我脱离陷阱，这份恩情我永远铭记，我会用身躯守护你。"]},
    "mia": {"name":"米娅","race":"翼人","role":"弓手","base_hp":52,"current_hp":52,"base_atk":19,"base_def":5,"base_mp":35,"current_mp":35,"recruit_quest":"sky_bird","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"sky_arrow","level":1,"exp":0,
    "dialog_low":["站在高处视野开阔，箭矢精准。","云层之上，能看见很远的地方。"],
    "dialog_mid":["很久没有自由飞翔了，跟着你，我不再被束缚。","我可以在空中侦查怪物位置。"],
    "dialog_high":["你让我重获自由，我将箭矢对准一切伤害你的敌人。"]},
    "zex": {"name":"泽克斯","race":"恶魔","role":"契约者","base_hp":60,"current_hp":60,"base_atk":21,"base_def":6,"base_mp":65,"current_mp":65,"recruit_quest":"demon_pact","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"demon_fire","level":1,"exp":0,
    "dialog_low":["恶魔契约需要代价，但我不会随便签订。","地狱火焰焚烧一切阻碍。"],
    "dialog_mid":["世人畏惧恶魔，但你愿意听我的故事。","黑暗力量有强大威力，但容易失控。"],
    "dialog_high":["我愿意与你缔结平等契约，并非主仆，而是并肩战友。"]},
    "nora": {"name":"诺拉","race":"天使","role":"圣疗师","base_hp":58,"current_hp":58,"base_atk":10,"base_def":7,"base_mp":75,"current_mp":75,"recruit_quest":"holy_trial","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"holy_heal","level":1,"exp":0,
    "dialog_low":["圣光可以治愈伤口，净化黑暗。","审判不是目的，救赎才是。"],
    "dialog_mid":["很多人认为天使高高在上，其实我也会疲惫。","我会治疗受伤的同伴。"],
    "dialog_high":["你的善良打动圣光，我愿一直为你和伙伴提供庇护。"]},
    "drake": {"name":"德雷克","race":"远古龙族","role":"龙法师","base_hp":160,"current_hp":160,"base_atk":28,"base_def":15,"base_mp":90,"current_mp":90,"recruit_quest":"dragon_peace","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"dragon_breath","level":1,"exp":0,
    "dialog_low":["龙族寿命漫长，见证无数兴衰。","魔王力量正在侵蚀这片大陆。"],
    "dialog_mid":["我厌倦战争，渴望大陆恢复和平。","龙息威力巨大，慎用。"],
    "dialog_high":["你想要拯救世界的决心，打动古老巨龙，我将古老力量借你。"]}
}
# 伙伴技能数据【A伙伴技能】
companion_skill_data = {
    "forge_strike": {"name":"锻铁重击","mp_cost":12,"damage":22,"desc":"托伦挥动铁锤，重击敌人"},
    "quick_shot": {"name":"速射","mp_cost":8,"damage":16,"desc":"薇诺快速射出箭矢"},
    "shadow_bolt": {"name":"暗影弹","mp_cost":14,"damage":24,"desc":"莫尔释放暗影能量攻击敌人"},
    "water_spike": {"name":"水之尖刺","mp_cost":16,"damage":26,"desc":"菲雅召唤水刺穿刺目标"},
    "dragon_fury": {"name":"龙怒斩","mp_cost":15,"damage":28,"desc":"卡伦释放龙裔之力斩击敌人"},
    "backstab": {"name":"背刺","mp_cost":10,"damage":30,"desc":"露露偷袭敌人弱点"},
    "nature_heal": {"name":"自然治愈","mp_cost":18,"heal":35,"desc":"瑟恩借助自然之力恢复队友生命"},
    "shadow_slash": {"name":"暗影斩","mp_cost":11,"damage":24,"desc":"希尔在阴影中斩击敌人"},
    "ground_slam": {"name":"大地震击","mp_cost":14,"damage":25,"desc":"格罗特猛砸地面冲击敌人"},
    "sky_arrow": {"name":"天箭","mp_cost":10,"damage":20,"desc":"米娅从空中射出强力箭矢"},
    "demon_fire": {"name":"地狱火","mp_cost":17,"damage":27,"desc":"泽克斯召唤地狱火焰灼烧敌人"},
    "holy_heal": {"name":"神圣治愈","mp_cost":20,"heal":40,"desc":"诺拉释放圣光，恢复队友血量"},
    "dragon_breath": {"name":"龙息","mp_cost":25,"damage":35,"desc":"德雷克喷出毁灭龙息"}
}
# =====================【女主养成模块：三位女主完整定义】=====================
# 每位女主含：身份、性格、故乡、喜好礼物、三档好感对话、约会事件、羁绊效果、告白台词
heroine_def = {
    "lina": {
        "name":"莉娜","race":"人类","role":"青梅竹马·料理师",
        "personality":"温柔善良的村庄少女，从小与你一起长大，最擅长烹饪，总是默默照顾着你。",
        "hometown":"冒险者村庄",
        "fav_gift":"sweet_cake",
        "buff_desc":"使用回复道具时，恢复量额外提升（=好感度/10）",
        "confess_line":"其实我……从很久以前就喜欢你了。今后也请让我一直陪在你身边。",
        "dialog_low":[
            "今天也要好好吃饭呀，冒险可是很消耗体力的。",
            "你回来啦！我给你留了晚饭。",
            "外面的世界危险吗？我会一直为你祈祷的。"
        ],
        "dialog_mid":[
            "看到你平安归来，我就放心了。",
            "我学做了新的甜点，想第一个给你尝尝。",
            "无论你去多远，村庄和我都会在这里等你回来。"
        ],
        "dialog_high":[
            "和你在一起的每一天，都是我珍贵的回忆。",
            "我想一直陪在你身边，和你一起走下去。",
            "你的梦想，就是我的梦想。"
        ],
        "date_events":[
            "你们在森林小径上散步，聊起童年的趣事，笑得很开心。",
            "莉娜为你准备了亲手做的便当，味道好极了。",
            "夕阳下，莉娜轻轻靠在你肩上，轻声说了句谢谢。"
        ]
    },
    "ella": {
        "name":"艾拉","race":"精灵","role":"草药师",
        "personality":"清冷而优雅的精灵少女，精通草药与治疗术，内心却十分温柔。",
        "hometown":"精灵森林",
        "fav_gift":"moonlight_flower",
        "buff_desc":"释放治愈术时，恢复量额外提升（=好感度/10）",
        "confess_line":"精灵的寿命很长，而我愿意把这漫长的时光，都交付给你。",
        "dialog_low":[
            "森林的草药，可以疗愈许多伤痛。",
            "你的伤要好好处理，别大意了。",
            "人类的世界，对我来说还很新鲜。"
        ],
        "dialog_mid":[
            "和你一起旅行的日子，让我见到了不一样的风景。",
            "我会用我的草药，守护你的健康。",
            "月光花在满月之夜，会发出柔和的微光。"
        ],
        "dialog_high":[
            "不知从何时起，我总会不自觉地想起你。",
            "我愿意把精灵的祝福，永远给予你。",
            "只要能待在你身边，无论森林还是远方，都是我的归宿。"
        ],
        "date_events":[
            "你们在月光下的花海中漫步，艾拉轻轻哼起了精灵的歌谣。",
            "艾拉采了一束野花，别在你的衣襟上。",
            "湖畔边，艾拉凝视着你的侧脸，久久没有说话。"
        ]
    },
    "sella": {
        "name":"塞拉","race":"人类","role":"女骑士",
        "personality":"正直而坚强的女骑士，剑术高超，恪守誓言，值得信赖。",
        "hometown":"王国都城",
        "fav_gift":"practice_sword",
        "buff_desc":"主角攻击力提升（=好感度/20）",
        "confess_line":"作为一名骑士，我发誓守护你；而作为一个人，我……想一直与你并肩。",
        "dialog_low":[
            "要一起切磋剑术吗？",
            "战场上，把后背交给我吧。",
            "坚持锻炼，才能变得更强大。"
        ],
        "dialog_mid":[
            "你的成长，我一直看在眼里。",
            "骑士的誓言，就是守护重要之人。",
            "和你并肩作战，让我感到安心。"
        ],
        "dialog_high":[
            "我的剑，愿为你而挥。",
            "不知不觉，你已成了我最想守护的人。",
            "无论前方是魔王还是深渊，我都会陪你走到最后。"
        ],
        "date_events":[
            "你们在演武场切磋剑术，塞拉眼中满是赞许。",
            "塞拉为你擦拭剑身，动作温柔而专注。",
            "城墙之上，塞拉与你并肩而立，眺望远方的落日。"
        ]
    }
}
# 好感度等级门槛（用于显示关系阶段与解锁上限）
AFFECTION_STAGES = [
    (0,   "陌生"),
    (10,  "相识"),
    (30,  "友好"),
    (60,  "亲密"),
    (90,  "挚友"),
    (100, "恋人")
]
# ============【扩展怪物表：每个场景多种怪】============
monsters = {
    # 森林入口
    "slime":         {"name":"史莱姆","hp":30,"attack":8,"reward_gold":20,"exp":10,
                      "drop_table":["potion_hp","iron_sword",None]},
    "wolf":          {"name":"野狼","hp":50,"attack":12,"reward_gold":35,"exp":18,
                      "drop_table":["potion_hp","leather_armor",None,"big_hp_potion"]},
    "mushroom":      {"name":"毒蘑菇怪","hp":40,"attack":10,"reward_gold":28,"exp":14,
                      "drop_table":["potion_hp","potion_mp",None]},
    "forest_spider": {"name":"森林蜘蛛","hp":45,"attack":13,"reward_gold":32,"exp":16,
                      "drop_table":["frost_dagger","potion_hp",None]},
    # 幽暗洞穴
    "goblin":     {"name":"哥布林","hp":45,"attack":10,"reward_gold":30,"exp":15,
                   "drop_table":["iron_sword","potion_mp",None]},
    "cave_bat":   {"name":"洞穴蝙蝠","hp":35,"attack":14,"reward_gold":26,"exp":13,
                   "drop_table":["potion_mp",None]},
    "stone_golem":{"name":"石魔像","hp":90,"attack":16,"reward_gold":70,"exp":35,
                   "drop_table":["iron_armor","iron_ore","chain_armor"]},
    "mine_worm":  {"name":"矿洞蠕虫","hp":70,"attack":15,"reward_gold":55,"exp":28,
                   "drop_table":["iron_ore","steel_ingot","potion_hp"]},
    # 古老遗迹
    "skeleton":  {"name":"骷髅兵","hp":65,"attack":17,"reward_gold":50,"exp":26,
                  "drop_table":["bronze_sword","potion_hp",None]},
    "ghost":     {"name":"幽魂","hp":55,"attack":19,"reward_gold":60,"exp":30,
                  "drop_table":["shadow_knife","potion_mp"]},
    "ruin_guard":{"name":"遗迹守卫","hp":110,"attack":20,"reward_gold":95,"exp":45,
                  "drop_table":["plate_armor","steel_ingot","big_hp_potion"]},
    "curse_mage":{"name":"诅咒法师","hp":75,"attack":24,"reward_gold":90,"exp":42,
                  "drop_table":["mage_robe","big_mp_potion","elven_bow"]},
    # 雪原
    "snow_wolf":  {"name":"雪狼","hp":85,"attack":20,"reward_gold":75,"exp":36,
                   "drop_table":["leather_armor","big_hp_potion",None]},
    "frost_troll":{"name":"冰霜巨魔","hp":140,"attack":26,"reward_gold":130,"exp":60,
                   "drop_table":["ice_staff","plate_armor","big_hp_potion"]},
    "snow_yeti":  {"name":"雪怪","hp":120,"attack":22,"reward_gold":110,"exp":50,
                   "drop_table":["chain_armor","big_hp_potion"]},
    "ice_element":{"name":"冰元素","hp":95,"attack":28,"reward_gold":120,"exp":55,
                   "drop_table":["frost_dagger","big_mp_potion"]},
    # 港湾
    "pirate":      {"name":"海盗","hp":80,"attack":21,"reward_gold":85,"exp":38,
                    "drop_table":["bronze_sword","potion_hp","leather_armor"]},
    "sea_serpent": {"name":"海蛇","hp":130,"attack":25,"reward_gold":140,"exp":62,
                    "drop_table":["wind_spear","big_hp_potion"]},
    "crab_monster":{"name":"巨蟹怪","hp":150,"attack":18,"reward_gold":120,"exp":55,
                    "drop_table":["plate_armor","steel_ingot"]},
    # 墓园
    "zombie":     {"name":"僵尸","hp":100,"attack":22,"reward_gold":90,"exp":42,
                   "drop_table":["blood_axe","potion_hp"]},
    "wraith":     {"name":"怨灵","hp":85,"attack":26,"reward_gold":110,"exp":50,
                   "drop_table":["shadow_cloak","big_mp_potion"]},
    "bone_mage":  {"name":"骸骨法师","hp":105,"attack":30,"reward_gold":140,"exp":65,
                   "drop_table":["void_scythe","big_mp_potion"]},
    "death_herald":{"name":"死神使者","hp":200,"attack":34,"reward_gold":220,"exp":100,
                   "drop_table":["abyss_dagger","abyss_armor"]},
    # 龙域
    "hell_hound":  {"name":"地狱犬","hp":150,"attack":32,"reward_gold":160,"exp":80,
                    "drop_table":["blood_axe","big_hp_potion"]},
    "dragon_guard":{"name":"龙裔卫兵","hp":180,"attack":36,"reward_gold":200,"exp":95,
                    "drop_table":["titan_greatsword","titan_armor"]},
    "black_dragon":{"name":"黑龙","hp":260,"attack":40,"reward_gold":320,"exp":150,
                    "drop_table":["dragon_axe","dragon_scale_armor"]},
    "demon":       {"name":"魔王","hp":500,"attack":50,"reward_gold":9999,"exp":999,
                    "drop_table":["celestial_blade","celestial_armor","super_hp_potion"]},
}
# ============【大量新增服装（带属性加成）】============
clothes_data = {
    "cloth01": {"name":"粗布外衣","price":100,"bonus":{}},
    "cloth02": {"name":"冒险者风衣","price":300,"bonus":{"def":1}},
    "cloth03": {"name":"贵族礼服","price":800,"bonus":{"atk":3}},
    "cloth04": {"name":"猎人皮衣","price":450,"bonus":{"def":2,"atk":1}},
    "cloth05": {"name":"精灵纱衣","price":1200,"bonus":{"def":3}},
    "cloth06": {"name":"暗黑法袍","price":1400,"bonus":{"atk":5}},
    "cloth07": {"name":"圣骑士铠甲外袍","price":1800,"bonus":{"def":5}},
    "cloth08": {"name":"水手短衫","price":350,"bonus":{"atk":1}},
    "cloth09": {"name":"雪地厚斗篷","price":900,"bonus":{"def":3}},
    "cloth10": {"name":"盗贼夜行衣","price":1100,"bonus":{"atk":6}},
    "cloth11": {"name":"龙纹战袍","price":2500,"bonus":{"atk":8,"def":6}},
    "cloth12": {"name":"天使圣袍","price":3000,"bonus":{"atk":4,"def":8}},
}
# ============【B道具商店：30+武器防具】============
shop_item_data = {
    # ---------- 消耗品 ----------
    "potion_hp":       {"name":"红药水","desc":"恢复30HP","type":"consume","hp":30,"price":30},
    "potion_mp":       {"name":"蓝药水","desc":"恢复25MP","type":"consume","mp":25,"price":40},
    "big_hp_potion":   {"name":"大生命药剂","desc":"恢复60HP","type":"consume","hp":60,"price":70},
    "big_mp_potion":   {"name":"大魔力药剂","desc":"恢复50MP","type":"consume","mp":50,"price":80},
    "super_hp_potion": {"name":"超级生命药","desc":"恢复150HP","type":"consume","hp":150,"price":180},
    "super_mp_potion": {"name":"超级魔力药","desc":"恢复120MP","type":"consume","mp":120,"price":200},
    # ---------- 武器（19） ----------
    "wooden_staff":   {"name":"新手木杖","desc":"攻击+5","type":"weapon","atk":5,"price":60},
    "iron_sword":     {"name":"铁剑","desc":"攻击+8","type":"weapon","atk":8,"price":120},
    "bronze_sword":   {"name":"青铜剑","desc":"攻击+11","type":"weapon","atk":11,"price":180},
    "steel_sword":    {"name":"钢剑","desc":"攻击+14","type":"weapon","atk":14,"price":300},
    "frost_dagger":   {"name":"寒冰匕首","desc":"攻击+16","type":"weapon","atk":16,"price":420},
    "elven_bow":      {"name":"精灵长弓","desc":"攻击+18","type":"weapon","atk":18,"price":480},
    "shadow_knife":   {"name":"暗影短刃","desc":"攻击+19","type":"weapon","atk":19,"price":520},
    "ice_staff":      {"name":"寒冰法杖","desc":"攻击+20","type":"weapon","atk":20,"price":560},
    "flame_blade":    {"name":"烈焰长剑","desc":"攻击+22","type":"weapon","atk":22,"price":650},
    "wind_spear":     {"name":"疾风长枪","desc":"攻击+23","type":"weapon","atk":23,"price":700},
    "thunder_hammer": {"name":"雷霆战锤","desc":"攻击+24","type":"weapon","atk":24,"price":760},
    "holy_spear":     {"name":"圣光长枪","desc":"攻击+26","type":"weapon","atk":26,"price":900},
    "blood_axe":      {"name":"血饮战斧","desc":"攻击+27","type":"weapon","atk":27,"price":980},
    "void_scythe":    {"name":"虚空镰刀","desc":"攻击+28","type":"weapon","atk":28,"price":1100},
    "phoenix_wand":   {"name":"凤凰法杖","desc":"攻击+30","type":"weapon","atk":30,"price":1250},
    "dragon_axe":     {"name":"龙鳞战斧","desc":"攻击+32","type":"weapon","atk":32,"price":1500},
    "titan_greatsword":{"name":"泰坦巨剑","desc":"攻击+35","type":"weapon","atk":35,"price":1900},
    "abyss_dagger":   {"name":"深渊匕首","desc":"攻击+38","type":"weapon","atk":38,"price":2300},
    "celestial_blade":{"name":"天界圣剑","desc":"攻击+45","type":"weapon","atk":45,"price":3200},
    # ---------- 防具（15） ----------
    "cloth_robe":     {"name":"布袍","desc":"防御+2","type":"armor","def":2,"price":60},
    "leather_armor":  {"name":"皮甲","desc":"防御+4","type":"armor","def":4,"price":100},
    "bronze_armor":   {"name":"青铜甲","desc":"防御+6","type":"armor","def":6,"price":180},
    "mage_robe":      {"name":"法师长袍","desc":"防御+6","type":"armor","def":6,"price":380},
    "chain_armor":    {"name":"锁子甲","desc":"防御+8","type":"armor","def":8,"price":280},
    "elf_cloak":      {"name":"精灵披风","desc":"防御+9","type":"armor","def":9,"price":420},
    "shadow_cloak":   {"name":"暗影斗篷","desc":"防御+10","type":"armor","def":10,"price":500},
    "iron_armor":     {"name":"铁甲","desc":"防御+12","type":"armor","def":12,"price":620},
    "plate_armor":    {"name":"板甲","desc":"防御+14","type":"armor","def":14,"price":750},
    "phoenix_robe":   {"name":"凤凰长袍","desc":"防御+16","type":"armor","def":16,"price":1000},
    "holy_armor":     {"name":"圣光铠甲","desc":"防御+18","type":"armor","def":18,"price":1600},
    "dragon_scale_armor":{"name":"龙鳞甲","desc":"防御+20","type":"armor","def":20,"price":1800},
    "abyss_armor":    {"name":"深渊铠甲","desc":"防御+23","type":"armor","def":23,"price":2300},
    "titan_armor":    {"name":"泰坦重甲","desc":"防御+26","type":"armor","def":26,"price":2800},
    "celestial_armor":{"name":"天界圣铠","desc":"防御+32","type":"armor","def":32,"price":3600},
    # ---------- 礼物（用于女主养成） ----------
    "flower_bouquet":       {"name":"鲜花束","desc":"赠送女主 +10好感","type":"gift","affection":10,"key":"flower_bouquet","price":50},
    "sweet_cake":           {"name":"甜点蛋糕","desc":"赠送女主 +12好感（莉娜最爱）","type":"gift","affection":12,"key":"sweet_cake","price":80},
    "moonlight_flower":     {"name":"月光花束","desc":"赠送女主 +15好感（艾拉最爱）","type":"gift","affection":15,"key":"moonlight_flower","price":100},
    "practice_sword":       {"name":"精制短剑","desc":"赠送女主 +20好感（塞拉最爱）","type":"gift","affection":20,"key":"practice_sword","price":200},
    "gem_pendant":          {"name":"宝石吊坠","desc":"赠送女主 +25好感","type":"gift","affection":25,"key":"gem_pendant","price":300},
    "music_box":            {"name":"八音盒","desc":"赠送女主 +35好感","type":"gift","affection":35,"key":"music_box","price":500},
    "dragon_scale_necklace":{"name":"龙鳞项链","desc":"赠送女主 +50好感","type":"gift","affection":50,"key":"dragon_scale_necklace","price":800},
    # ---------- 材料 ----------
    "iron_ore":   {"name":"铁矿石","desc":"托伦锻造装备材料","type":"material","price":40},
    "steel_ingot":{"name":"钢锭","desc":"高级锻造材料","type":"material","price":120},
    "dragon_ore": {"name":"龙晶矿","desc":"顶级锻造材料","type":"material","price":400},
}
# 场景定义（每张地图多个怪物）
scene_data = {
    "forest_entrance": {"name":"森林入口","desc":"茂密森林的入口，能听到鸟兽声响", "unlock":True,
                        "can_battle":["slime","wolf","mushroom","forest_spider"]},
    "village":         {"name":"冒险者村庄","desc":"宁静的小村庄，有商店与居民","unlock":True,
                        "can_battle":[]},
    "cave":            {"name":"幽暗洞穴","desc":"黑漆漆的矿洞，里面藏着矿石与危险","unlock":False,
                        "can_battle":["goblin","cave_bat","stone_golem","mine_worm"]},
    "ruin":            {"name":"古老遗迹","desc":"破碎的古代神殿，封印着秘密","unlock":False,
                        "can_battle":["skeleton","ghost","ruin_guard","curse_mage"]},
    "snow":            {"name":"雪原","desc":"冰天雪地的北方荒原","unlock":False,
                        "can_battle":["snow_wolf","frost_troll","snow_yeti","ice_element"]},
    "harbor":          {"name":"港湾","desc":"渔船停靠的港口","unlock":False,
                        "can_battle":["pirate","sea_serpent","crab_monster"]},
    "graveyard":       {"name":"墓园","desc":"寂静墓地，亡灵徘徊于此","unlock":False,
                        "can_battle":["zombie","wraith","bone_mage","death_herald"]},
    "dragon_unlock":   {"name":"龙域","desc":"巨龙栖息之地，魔王的据点","unlock":False,
                        "can_battle":["hell_hound","dragon_guard","black_dragon","demon"]}
}
# 主角技能
skill_data = {
    "power_strike": {"name":"强力一击","mp_cost":15,"damage":25,"desc":"消耗魔力打出强力一击"},
    "heal": {"name":"治愈术","mp_cost":20,"heal":30,"desc":"恢复自身生命值"}
}
# =====================【D 全地图可互动NPC系统】=====================
# 每个NPC：name 名称 / scene 所在场景 / dialog 对话 /
#          可选 action 特殊交互 / gift_item 一次性赠礼 / reward_gold 一次性金币 / once 是否只触发一次
npc_data = {
    # ========== 森林入口 ==========
    "herbalist": {
        "name":"采药人","scene":"forest_entrance",
        "dialog":[
            "月光花生长在森林深处的小溪旁，会散发银色微光。",
            "采集草药时要小心毒蘑菇怪，别被它喷到。",
            "这片森林药材丰富，红药水的原料就来自这里。"
        ]
    },
    "lost_traveler": {
        "name":"迷路的旅人","scene":"forest_entrance",
        "dialog":[
            "我本想去冒险者村庄，却在森林里迷了路……",
            "沿着一路向东走，就能看到村庄的炊烟。",
            "谢谢你为我指路！这点心意请务必收下。"
        ],
        "reward_gold":20,"once":True
    },
    "tree_spirit": {
        "name":"树之精灵","scene":"forest_entrance",
        "dialog":[
            "森林能听见你的脚步声，旅人。",
            "黑暗力量正悄悄腐蚀树根，请务必小心。",
            "愿自然的祝福与你同在。"
        ],
        "action":"bless_heal"
    },
    # ========== 冒险者村庄 ==========
    "elder": {
        "name":"村长","scene":"village",
        "dialog":[
            "欢迎来到冒险者村庄！森林深处的泉水被黑暗力量污染了……",
            "如果你愿意帮忙收集月光花净化泉水，我会很感激。",
            "洞穴藏有珍贵矿石，但洞穴大门紧锁，需要古老钥匙。",
            "收集完3朵月光花，泉水就可以净化完成。"
        ],
        "dialog_after_moonflower":[
            "感谢你净化泉水！村子水源恢复清澈，村民都很感激你。",
            "黑暗力量正在这片大陆蔓延，你一定要小心魔王。",
            "如果你继续冒险，村庄永远是你的落脚点。"
        ]
    },
    "hunter": {
        "name":"老猎人","scene":"village",
        "dialog":[
            "森林里野狼很多，小心一点。",
            "听说遗迹里藏着古老宝物，但被怪物占领了。",
            "雪原在北方，那里寒冷刺骨，野兽凶猛。"
        ],
        "dialog_after_ruin":[
            "你已经找到了遗迹！那里埋藏古代文明的秘密，小心亡灵。",
            "墓园就在遗迹附近，亡魂常年徘徊。"
        ],
        "action":"unlock_ruin"
    },
    "merchant": {
        "name":"旅行商人","scene":"village",
        "dialog":[
            "我出售各种药品和装备，需要就告诉我。",
            "港湾在东边，等你实力足够就能前往。"
        ],
        "dialog_rich":[
            "哇，你看起来装备精良！看来冒险收获丰厚。",
            "需要大量补给随时找我。"
        ],
        "action":"shop"
    },
    "baker": {
        "name":"面包师","scene":"village",
        "dialog":[
            "刚出炉的面包，香气扑鼻！",
            "冒险前吃顿饱饭，才有力气战斗。",
            "给，这是刚烤好的，拿去补充体力吧。"
        ],
        "gift_item":"potion_hp","once":True
    },
    "blacksmith_apprentice": {
        "name":"铁匠学徒","scene":"village",
        "dialog":[
            "我师父托伦出远门了，我还没学成手艺。",
            "锻造需要铁矿石和钢锭。",
            "若见到托伦，请替我向他问好。"
        ]
    },
    "village_child": {
        "name":"村中孩童","scene":"village",
        "dialog":[
            "你是冒险者吗？好厉害！",
            "能给我讲讲外面的故事吗？",
            "我把这颗漂亮的石头送给你！"
        ],
        "gift_item":"iron_ore","once":True
    },
    # ========== 幽暗洞穴 ==========
    "miner": {
        "name":"矿工","scene":"cave",
        "dialog":[
            "这里的矿石品质不错，但要小心石魔像。",
            "矿洞蠕虫会突然从土里钻出来。",
            "铁矿石和钢锭都能在这里挖到。"
        ]
    },
    "mysterious_merchant": {
        "name":"神秘商人","scene":"cave",
        "dialog":[
            "在洞穴里摆摊，生意倒也清静。",
            "我这里有稀奇古怪的货物。",
            "要买点什么吗？"
        ],
        "action":"shop"
    },
    "cave_explorer": {
        "name":"洞穴探险家","scene":"cave",
        "dialog":[
            "我在地图上标记了矿石富集区。",
            "再往里走会更危险，量力而行。",
            "传说洞穴深处藏着通往古老遗迹的秘密通道。"
        ]
    },
    # ========== 古老遗迹 ==========
    "archaeologist": {
        "name":"考古学家","scene":"ruin",
        "dialog":[
            "这座遗迹属于失落的古代文明。",
            "遗迹深处的封印，与魔王的力量有关。",
            "北方的雪原，埋藏着更多真相。"
        ],
        "action":"unlock_snow"
    },
    "ghost_scholar": {
        "name":"幽灵学者","scene":"ruin",
        "dialog":[
            "我生前研究这片遗迹，死后仍在探索。",
            "不要害怕，亡灵并非都是敌人。",
            "我可以为你恢复一些魔力。"
        ],
        "action":"bless_mp"
    },
    # ========== 雪原 ==========
    "snow_hunter": {
        "name":"雪原猎人","scene":"snow",
        "dialog":[
            "冰霜巨魔的巢穴在雪山深处。",
            "雪怪皮糙肉厚，别硬碰硬。",
            "东边是港湾，那里有通往海外的船只。"
        ],
        "action":"unlock_harbor"
    },
    "snow_maiden": {
        "name":"雪女","scene":"snow",
        "dialog":[
            "这片雪原是我的故乡。",
            "你的善意，我能感受到。",
            "愿冰雪庇护你前行。"
        ],
        "action":"bless_def"
    },
    "ice_merchant": {
        "name":"冰晶商人","scene":"snow",
        "dialog":[
            "我在雪原采集冰晶制作饰品。",
            "要不要看看我的货物？",
            "雪原的怪物身上有不少好东西。"
        ],
        "action":"shop"
    },
    # ========== 港湾 ==========
    "captain": {
        "name":"老船长","scene":"harbor",
        "dialog":[
            "我年轻的时候，驾船远航过许多地方。",
            "港湾南边有片墓园，常年阴气森森。",
            "海上风浪再大，也大不过人心。"
        ],
        "action":"unlock_graveyard"
    },
    "fisherman": {
        "name":"渔夫","scene":"harbor",
        "dialog":[
            "海蛇最近很猖獗，渔船都不敢出海了。",
            "巨蟹怪的钳子能夹断缆绳。",
            "今天收获不错，分你一条鱼补补身子。"
        ],
        "gift_item":"potion_hp","once":True
    },
    "sea_merchant": {
        "name":"海上商人","scene":"harbor",
        "dialog":[
            "我从海外带回许多稀有货物。",
            "要看看吗？都是好东西。",
            "金币带够了吗？"
        ],
        "action":"shop"
    },
    # ========== 墓园 ==========
    "gravekeeper": {
        "name":"守墓人","scene":"graveyard",
        "dialog":[
            "这里是亡者安息之地，请保持肃静。",
            "死神使者是魔王的爪牙，盘踞在墓园深处。",
            "击败墓园深处的邪恶，通往龙域的道路就会显现。"
        ],
        "action":"unlock_dragon"
    },
    "undead_priest": {
        "name":"亡灵牧师","scene":"graveyard",
        "dialog":[
            "我以圣光安抚亡魂，也安抚生者。",
            "你的队伍中若有人受伤，我可以帮忙。",
            "愿圣光与你同在。"
        ],
        "action":"heal_team"
    },
    # ========== 龙域 ==========
    "dragon_elder": {
        "name":"龙族长老","scene":"dragon_unlock",
        "dialog":[
            "年轻的勇者，你终于来到了龙域。",
            "黑龙被魔王腐蚀了心智，已非我族。",
            "击败黑龙与魔王，还大陆以和平。"
        ],
        "action":"bless_all"
    },
    "fallen_hero": {
        "name":"堕落的勇士","scene":"dragon_unlock",
        "dialog":[
            "我曾挑战魔王，却败于黑暗之下。",
            "不要重蹈我的覆辙，勇者。",
            "这把武器，或许能帮到你。"
        ],
        "gift_item":"phoenix_wand","once":True
    }
}
# ===================== 玩家初始化 =====================
player = {
    "name": "",
    "level": 1,
    "exp": 0,
    "next_exp": 100,
    "hp": 100,
    "max_hp": 100,
    "mp": 50,
    "max_mp": 50,
    "base_attack": 15,
    "base_defense": 5,
    "gold": 500,
    "inventory": [],
    "location": "forest_entrance",
    "has_key": False,
    "game_over": False,
    "quest_list": [],
    "quest_moonflower": False,
    "moonflower_count": 0,
    "moonflower_done": False,
    "quest_dragon": False,
    "affection": {"lina":0,"ella":0,"sella":0},
    "heroine_confess": {"lina":False,"ella":False,"sella":False},
    "npc_affection": {"elder":0,"hunter":0,"merchant":0},
    "npc_once": {},
    "npc_gift_got": {},
    "companions": companion_def,
    "team": [],
    "owned_clothes": [],
    "wearing": {
        "player": None,
        "lina": None,
        "ella": None,
        "sella": None
    },
    "equip": {
        "weapon": None,
        "armor": None
    },
    "skills": ["power_strike", "heal"],
    "parent_story_1": False,
    "parent_story_2": False,
    "parent_story_3": False,
    "cave_unlock": False,
    "village_unlock": True,
    "ruin_unlock": False,
    "snow_unlock": False,
    "harbor_unlock": False,
    "graveyard_unlock": False,
    "dragon_unlock": False,
    "have_iron_ore": False
}
# ===================== 属性计算函数 =====================
def calc_total_stats():
    atk = player["base_attack"]
    df = player["base_defense"]
    maxhp = player["max_hp"]
    if player["equip"]["weapon"]:
        atk += player["equip"]["weapon"]["atk"]
    if player["equip"]["armor"]:
        df += player["equip"]["armor"]["def"]
    # 服装加成
    cloth_id = player["wearing"].get("player")
    if cloth_id and cloth_id in clothes_data:
        b = clothes_data[cloth_id].get("bonus", {})
        atk += b.get("atk", 0)
        df += b.get("def", 0)
    # 女主羁绊：塞拉（好感度/20 转化为攻击力）
    atk += player["affection"].get("sella", 0) // 20
    return atk, df, maxhp
def calc_companion_stats(cid):
    comp = player["companions"][cid]
    maxhp = comp["base_hp"]
    atk = comp["base_atk"]
    df = comp["base_def"]
    if comp["equip"]["weapon"]:
        atk += comp["equip"]["weapon"]["atk"]
    if comp["equip"]["armor"]:
        df += comp["equip"]["armor"]["def"]
    return maxhp, atk, df
# ===================== 等级与经验系统 =====================
def gain_exp(amount):
    player["exp"] += amount
    print_slow(f"✨获得经验 {amount} 点！（{player['exp']}/{player['next_exp']}）")
    leveled = False
    while player["exp"] >= player["next_exp"]:
        player["exp"] -= player["next_exp"]
        player["level"] += 1
        player["max_hp"] += 15
        player["max_mp"] += 8
        player["base_attack"] += 3
        player["base_defense"] += 2
        player["hp"] = player["max_hp"]
        player["mp"] = player["max_mp"]
        player["next_exp"] = int(player["next_exp"] * 1.5)
        leveled = True
    if leveled:
        print_slow(f"🎉升级！当前等级 Lv.{player['level']}，属性全面提升，HP/MP已回满！")
def gain_companion_exp(cid, amount):
    comp = player["companions"][cid]
    comp.setdefault("level", 1)
    comp.setdefault("exp", 0)
    comp["exp"] += amount
    need = 50 * comp["level"]
    leveled = False
    while comp["exp"] >= need:
        comp["exp"] -= need
        comp["level"] += 1
        comp["base_hp"] += 8
        comp["base_atk"] += 2
        comp["base_def"] += 1
        comp["base_mp"] += 5
        comp["current_hp"] = comp["base_hp"]
        comp["current_mp"] = comp["base_mp"]
        need = 50 * comp["level"]
        leveled = True
    if leveled:
        print_slow(f"🌟{comp['name']}升级到 Lv.{comp['level']}！HP/MP已回满。")
# =====================【C任务完成检测】包含cave_iron洞穴矿石任务 =====================
def check_quest_complete():
    for q in player["quest_list"]:
        if q["complete"]:
            continue
        if q["id"] == "cave_iron" and player["have_iron_ore"] and q["progress"] < q["target"]:
            q["progress"] = 1
        for cid, comp in player["companions"].items():
            if comp["recruit_quest"] == q["id"] and q["progress"] >= q["target"]:
                q["complete"] = True
                comp["recruited"] = True
                if cid not in player["team"]:
                    player["team"].append(cid)
                print_slow(f"\n🎉任务完成！【{q['desc']}】")
                print_slow(f"{comp['name']}正式加入你的队伍！")
    if player["quest_moonflower"] and player["moonflower_count"] >= 3 and not player["moonflower_done"]:
        print_slow("\n🎉月光花任务完成！泉水被净化。")
        player["quest_moonflower"] = False
        player["moonflower_done"] = True
# ===================== 任务日志 quest_log =====================
def quest_log():
    print_slow("\n===== 📜 任务日志 =====")
    print_slow("【主线任务】击败魔王，终结黑暗！")
    print_slow("✅主线任务：已完成" if player["game_over"] else "🔄主线任务：进行中")
    print_slow("\n【支线任务】")
    if player["quest_moonflower"]:
        print_slow(f"月光花净化泉水：收集月光花 {player['moonflower_count']}/3")
    elif player["moonflower_done"]:
        print_slow("✅月光花净化泉水：任务已完成")
    else:
        print_slow("月光花净化泉水：未接取")
    print_slow("\n【女主养成进度】")
    for hid, h in heroine_def.items():
        aff = player["affection"].get(hid, 0)
        print_slow(f"{h['name']}：好感 {aff} | {affection_stage(hid, aff)}")
    print_slow("\n【伙伴招募任务】")
    has_recruit_quest = False
    for cid, comp in player["companions"].items():
        if not comp["recruited"]:
            has_recruit_quest = True
            print_slow(f"{comp['name']}：招募任务【{comp['recruit_quest']}】待完成")
    if not has_recruit_quest:
        print_slow("所有伙伴招募任务已完成 / 暂无招募任务")
    print_slow("\n【其他任务】")
    if len(player["quest_list"]) == 0:
        print_slow("暂无额外任务")
    else:
        for q in player["quest_list"]:
            status = "✅已完成" if q["complete"] else "🔄进行中"
            print_slow(f"{q['desc']} 进度：{q['progress']}/{q['target']} | {status}")
    print_slow("\n按回车返回")
    input()
# ===================== 营地休息，全队回血回蓝 =====================
def camp_rest():
    print_slow("\n===== ⛺营地休息 =====")
    print_slow("在营地休息，恢复主角与所有伙伴血量，主角恢复魔力。")
    full_hp_player = calc_total_stats()[2]
    player["hp"] = full_hp_player
    player["mp"] = player["max_mp"]
    for cid in player["companions"]:
        comp = player["companions"][cid]
        max_c_hp, _, _ = calc_companion_stats(cid)
        comp["current_hp"] = max_c_hp
        comp["current_mp"] = comp["base_mp"]
    print_slow("✅全队血量完全恢复，所有人魔力回满！")
    input("按回车返回")
# ===================== 伙伴对话招募函数 =====================
def talk_companion(companion_id):
    comp = player["companions"][companion_id]
    print_slow(f"\n【{comp['name']} | {comp['race']} | {comp['role']}】")
    if comp["recruited"]:
        aff = comp["affection"]
        if aff < 30:
            dialogue_pool = comp["dialog_low"]
        elif aff < 70:
            dialogue_pool = comp["dialog_mid"]
        else:
            dialogue_pool = comp["dialog_high"]
        talk_line = random.choice(dialogue_pool)
        print_slow(f"{comp['name']}：{talk_line}")
        print_slow("1.对话提升好感 2.放回营地 3.返回")
        opt = input(">>> ")
        if opt == "1":
            comp["affection"] += 8
            print_slow(f"{comp['name']}：与你交谈很愉快！好感+8，当前好感{comp['affection']}")
        elif opt == "2":
            if companion_id in player["team"]:
                player["team"].remove(companion_id)
                print_slow(f"{comp['name']}回到营地待命。")
        return
    print_slow(f"{comp['name']}：我可以加入你的队伍，完成我的心愿即可。")
    print_slow("1.接受招募任务 2.离开")
    opt = input(">>> ")
    if opt == "1":
        exist = False
        for q in player["quest_list"]:
            if q["id"] == comp["recruit_quest"]:
                exist = True
                break
        if not exist:
            player["quest_list"].append({
                "id": comp["recruit_quest"],
                "desc": f"招募{comp['name']}，完成【{comp['recruit_quest']}】",
                "progress": 0,
                "target": 1,
                "complete": False
            })
            print_slow(f"📜接取招募支线：{comp['recruit_quest']}，前往任务日志查看进度！")
        else:
            print_slow("你已经接取该任务了，去完成任务再来找他！")
    elif opt == "2":
        return
    else:
        print_slow("输入错误")
# ===================== 背包页面 =====================
def inventory_page():
    print_slow("\n===== 🎒背包 =====")
    if len(player["inventory"]) == 0:
        print_slow("背包空空如也")
        input("回车返回")
        return
    for idx, it in enumerate(player["inventory"]):
        print_slow(f"{idx+1}. {it['name']} | {it['desc']}")
    print_slow("\n选择物品序号查看详情，0返回")
    sel = input(">>> ")
    if not sel.isdigit():
        return
    sel_idx = int(sel) - 1
    if sel_idx < 0 or sel_idx >= len(player["inventory"]):
        return
    it = player["inventory"][sel_idx]
    print_slow(f"\n【{it['name']}】{it['desc']}")
    print_slow("1.使用  2.穿戴(武器/防具)  3.丢弃  其他返回")
    action = input(">>> ")
    if action == "1":
        if it["type"] == "consume":
            if "hp" in it:
                heal_val = it["hp"] + player["affection"].get("lina", 0) // 10
                player["hp"] = min(player["max_hp"], player["hp"] + heal_val)
                print_slow(f"使用{it['name']}，恢复{heal_val}血量！")
            if "mp" in it:
                player["mp"] = min(player["max_mp"], player["mp"] + it["mp"])
                print_slow(f"使用{it['name']}，恢复{it['mp']}魔力！")
            player["inventory"].pop(sel_idx)
        elif it["type"] == "gift":
            print_slow("💝 这是礼物，请在【女主养成】中赠送给她。")
        else:
            print_slow("这个物品无法直接使用。")
    elif action == "2":
        if it["type"] == "weapon":
            if player["equip"]["weapon"] is not None:
                player["inventory"].append(player["equip"]["weapon"])
            player["equip"]["weapon"] = it
            player["inventory"].pop(sel_idx)
            print_slow(f"✅装备武器：{it['name']}")
        elif it["type"] == "armor":
            if player["equip"]["armor"] is not None:
                player["inventory"].append(player["equip"]["armor"])
            player["equip"]["armor"] = it
            player["inventory"].pop(sel_idx)
            print_slow(f"✅装备防具：{it['name']}")
        else:
            print_slow("❌该物品不是武器或防具，无法穿戴！")
    if action == "3":
        if it["type"] == "quest":
            print_slow(f"❌ {it['name']} 是任务道具，不能丢弃！")
            return
        player["inventory"].pop(sel_idx)
        print_slow(f"丢弃了 {it['name']}")
        return
# ===================== 服装店 =====================
def clothing_shop():
    print_slow("\n===== 👗服装商店 =====")
    for cid, data in clothes_data.items():
        b = data.get("bonus", {})
        bstr = " ".join(f"{k}+{v}" for k, v in b.items()) if b else "无加成"
        print_slow(f"{cid} : {data['name']} [{bstr}] 价格:{data['price']}金币")
    print_slow("输入服装ID购买，0离开")
    buy_id = input(">>> ")
    if buy_id == "0":
        return
    if buy_id in clothes_data:
        if buy_id in player["owned_clothes"]:
            print_slow("你已经拥有这件服装，无需重复购买！")
        elif player["gold"] >= clothes_data[buy_id]["price"]:
            player["gold"] -= clothes_data[buy_id]["price"]
            player["owned_clothes"].append(buy_id)
            print_slow(f"购买成功：{clothes_data[buy_id]['name']}")
        else:
            print_slow("金币不足！")
    else:
        print_slow("不存在这件服装")
# ===================== 主角换装 =====================
def wear_clothes():
    print_slow("\n===== 👗 更换服装 =====")
    if not player["owned_clothes"]:
        print_slow("你还没有任何服装，去服装店购买吧！")
        input("回车返回")
        return
    current = player["wearing"].get("player")
    cur_name = clothes_data[current]["name"] if current else "无"
    print_slow(f"当前穿着：{cur_name}")
    print_slow("0. 脱下服装")
    for idx, cid in enumerate(player["owned_clothes"]):
        c = clothes_data[cid]
        b = c.get("bonus", {})
        bstr = " ".join(f"{k}+{v}" for k, v in b.items()) if b else "无加成"
        mark = " ★当前" if current == cid else ""
        print_slow(f"{idx+1}. {c['name']} [{bstr}]{mark}")
    print_slow("输入编号更换，-1 返回")
    sel = input(">>> ")
    if not sel.lstrip("-").isdigit():
        return
    n = int(sel)
    if n == -1:
        return
    if n == 0:
        player["wearing"]["player"] = None
        print_slow("你脱下了服装。")
        input("回车返回")
        return
    if 1 <= n <= len(player["owned_clothes"]):
        cid = player["owned_clothes"][n-1]
        player["wearing"]["player"] = cid
        print_slow(f"✅你穿上了【{clothes_data[cid]['name']}】")
    input("回车返回")
# ====================================================================
# ==================== 💕 女主养成模块（完整实现） ====================
# ====================================================================
def affection_stage(hid, aff):
    """根据好感度返回关系阶段文字（已告白则显示恋人）"""
    if player.get("heroine_confess", {}).get(hid):
        return "💍恋人"
    stage = "陌生"
    for need, name in AFFECTION_STAGES:
        if aff >= need:
            stage = name
    if aff >= 100 and not player.get("heroine_confess", {}).get(hid):
        stage = "💘挚友（可告白）"
    return stage
def heroine_menu():
    """女主养成主入口：列出三位女主及其好感与关系"""
    print_slow("\n===== 💕 女主养成 =====")
    print_slow("培养与三位女主的感情，解锁专属对话与羁绊加成！")
    hlist = list(heroine_def.items())
    for i, (hid, h) in enumerate(hlist):
        aff = player["affection"].get(hid, 0)
        print_slow(f"{i+1}. {h['name']}（{h['race']}·{h['role']}）好感:{aff} | {affection_stage(hid, aff)}")
    print_slow("0. 返回")
    sel = input(">>> ")
    if not sel.isdigit() or int(sel) == 0:
        return
    si = int(sel) - 1
    if si < 0 or si >= len(hlist):
        print_slow("序号无效！")
        return
    heroine_detail(hlist[si][0])
def heroine_detail(hid):
    """单个女主界面循环：对话/送礼/约会/换装/告白"""
    h = heroine_def[hid]
    while True:
        aff = player["affection"].get(hid, 0)
        stage = affection_stage(hid, aff)
        print_slow(f"\n===== 【{h['name']}】 =====")
        print_slow(f"身份：{h['race']} · {h['role']}")
        print_slow(f"性格：{h['personality']}")
        print_slow(f"故乡：{h['hometown']}")
        print_slow(f"好感度：{aff} | 关系：{stage}")
        print_slow(f"羁绊效果：{h['buff_desc']}")
        print_slow("1.对话  2.赠送礼物  3.约会  4.换装  5.告白  0.返回")
        opt = input(">>> ")
        if opt == "1":
            talk_heroine(hid)
        elif opt == "2":
            gift_heroine(hid)
        elif opt == "3":
            date_heroine(hid)
        elif opt == "4":
            dress_heroine(hid)
        elif opt == "5":
            confess_heroine(hid)
        elif opt == "0":
            return
        else:
            print_slow("无效选项！")
def talk_heroine(hid):
    """与女主对话，按好感区间选择不同语气，好感+3"""
    h = heroine_def[hid]
    aff = player["affection"].get(hid, 0)
    if aff < 30:
        pool = h["dialog_low"]
    elif aff < 60:
        pool = h["dialog_mid"]
    else:
        pool = h["dialog_high"]
    line = random.choice(pool)
    print_slow(f"\n{h['name']}：{line}")
    player["affection"][hid] = aff + 3
    print_slow(f"（{h['name']}好感度 +3，当前 {player['affection'][hid]}）")
    input("回车返回")
def gift_heroine(hid):
    """赠送礼物：从背包挑选 gift 类物品，喜爱礼物额外1.5倍"""
    h = heroine_def[hid]
    gifts = [(i, it) for i, it in enumerate(player["inventory"]) if it.get("type") == "gift"]
    if not gifts:
        print_slow("背包里没有礼物！可到道具商店购买鲜花、甜点等礼物。")
        input("回车返回")
        return
    print_slow(f"\n===== 赠送礼物给 {h['name']} =====")
    for n, (_, it) in enumerate(gifts):
        fav = " ★最喜欢" if it.get("key") == h["fav_gift"] else ""
        print_slow(f"{n+1}. {it['name']}（好感+{it.get('affection',0)}）{fav}")
    print_slow("0. 返回")
    s = input(">>> ")
    if not s.isdigit() or int(s) == 0:
        return
    si = int(s) - 1
    if si < 0 or si >= len(gifts):
        print_slow("序号无效！")
        return
    real_i, gift = gifts[si]
    val = gift.get("affection", 0)
    if gift.get("key") == h["fav_gift"]:
        val = int(val * 1.5)
        print_slow(f"这是{h['name']}最喜欢的礼物，她露出了惊喜的笑容！")
    player["inventory"].pop(real_i)
    player["affection"][hid] += val
    print_slow(f"你送出了【{gift['name']}】，{h['name']}好感度 +{val}，当前 {player['affection'][hid]}！")
    input("回车返回")
def date_heroine(hid):
    """约会：消耗金币，随机触发约会事件，提升好感"""
    h = heroine_def[hid]
    date_options = [
        ("森林散步", 0, 5),
        ("湖畔赏景", 50, 10),
        ("豪华晚餐", 150, 18),
        ("星空赏月", 200, 25),
    ]
    print_slow(f"\n===== 与 {h['name']} 约会 =====")
    for n, (name, cost, val) in enumerate(date_options):
        print_slow(f"{n+1}. {name}（{cost}金币，+{val}好感）")
    print_slow("0. 返回")
    s = input(">>> ")
    if not s.isdigit() or int(s) == 0:
        return
    si = int(s) - 1
    if si < 0 or si >= len(date_options):
        print_slow("序号无效！")
        return
    name, cost, val = date_options[si]
    if player["gold"] < cost:
        print_slow("金币不足！")
        input("回车返回")
        return
    player["gold"] -= cost
    player["affection"][hid] += val
    event = random.choice(h["date_events"])
    print_slow(f"\n你们来到{name}……")
    print_slow(f"{event}")
    print_slow(f"（{h['name']}好感度 +{val}，当前 {player['affection'][hid]}）")
    input("回车返回")
def dress_heroine(hid):
    """为女主换装：使用已拥有的服装，换装好感+2（女主换装为外观向）"""
    h = heroine_def[hid]
    if not player["owned_clothes"]:
        print_slow("你还没有任何服装，去服装店购买吧！")
        input("回车返回")
        return
    current = player["wearing"].get(hid)
    cur_name = clothes_data[current]["name"] if current else "无"
    print_slow(f"\n===== 为 {h['name']} 换装 =====")
    print_slow(f"当前穿着：{cur_name}")
    print_slow("0. 脱下服装")
    for idx, cid in enumerate(player["owned_clothes"]):
        mark = " ★当前" if current == cid else ""
        print_slow(f"{idx+1}. {clothes_data[cid]['name']}{mark}")
    print_slow("输入编号换装，-1 返回")
    sel = input(">>> ")
    if not sel.lstrip("-").isdigit():
        return
    n = int(sel)
    if n == -1:
        return
    if n == 0:
        player["wearing"][hid] = None
        print_slow(f"{h['name']}脱下了服装。")
        input("回车返回")
        return
    if 1 <= n <= len(player["owned_clothes"]):
        cid = player["owned_clothes"][n-1]
        player["wearing"][hid] = cid
        player["affection"][hid] += 2
        print_slow(f"✅{h['name']}穿上了【{clothes_data[cid]['name']}】，好感度+2！")
    input("回车返回")
def confess_heroine(hid):
    """告白：好感度≥100 时可告白，成功后成为恋人（最高羁绊）"""
    h = heroine_def[hid]
    if player.get("heroine_confess", {}).get(hid):
        print_slow(f"你和{h['name']}已经是恋人了，感情十分甜蜜。")
        input("回车返回")
        return
    aff = player["affection"].get(hid, 0)
    if aff < 100:
        print_slow(f"{h['name']}的好感度还不足以告白（需要100，当前{aff}）。")
        input("回车返回")
        return
    print_slow(f"\n你鼓起勇气，向{h['name']}告白……")
    print_slow(f"{h['name']}：{h['confess_line']}")
    player["heroine_confess"][hid] = True
    print_slow(f"💕{h['name']}接受了你的告白，你们成为了恋人！")
    print_slow("✨羁绊效果已提升至最高阶！")
    input("回车返回")
# ===================== 伙伴装备 =====================
def equip_companion():
    if not player["team"]:
        print_slow("❌队伍中没有伙伴！先去招募伙伴吧。")
        input("回车返回")
        return
    print_slow("\n===== 🛡️ 为伙伴装备 =====")
    team_list = list(player["team"])
    for idx, cid in enumerate(team_list):
        comp = player["companions"][cid]
        w = comp["equip"]["weapon"]["name"] if comp["equip"]["weapon"] else "无"
        a = comp["equip"]["armor"]["name"] if comp["equip"]["armor"] else "无"
        lv = comp.get("level", 1)
        print_slow(f"{idx+1}. {comp['name']} (Lv.{lv}) | 武器：{w} | 防具：{a}")
    print_slow("0. 返回")
    sel = input(">>> ")
    if not sel.isdigit() or int(sel) == 0:
        return
    si = int(sel) - 1
    if si < 0 or si >= len(team_list):
        print_slow("序号无效！")
        input("回车返回")
        return
    cid = team_list[si]
    comp = player["companions"][cid]
    print_slow(f"\n为【{comp['name']}】更换装备：")
    print_slow("1.装备武器  2.装备防具  3.卸下武器  4.卸下防具  0.返回")
    opt = input(">>> ")
    def pick_and_equip(slot, item_type, label):
        candidates = [(i, it) for i, it in enumerate(player["inventory"]) if it["type"] == item_type]
        if not candidates:
            print_slow(f"背包中没有可装备的{label}！")
            input("回车返回")
            return
        for n, (_, it) in enumerate(candidates):
            print_slow(f"{n+1}. {it['name']} | {it['desc']}")
        s = input(">>> ")
        if not s.isdigit() or int(s) == 0:
            return
        ci = int(s) - 1
        if 0 <= ci < len(candidates):
            real_i, gear = candidates[ci]
            if comp["equip"][slot]:
                player["inventory"].append(comp["equip"][slot])
            comp["equip"][slot] = gear
            player["inventory"].pop(real_i)
            print_slow(f"✅{comp['name']}装备了【{gear['name']}】！")
    if opt == "1":
        pick_and_equip("weapon", "weapon", "武器")
    elif opt == "2":
        pick_and_equip("armor", "armor", "防具")
    elif opt == "3":
        if comp["equip"]["weapon"]:
            player["inventory"].append(comp["equip"]["weapon"])
            print_slow(f"卸下了【{comp['equip']['weapon']['name']}】")
            comp["equip"]["weapon"] = None
        else:
            print_slow("该伙伴没有装备武器。")
    elif opt == "4":
        if comp["equip"]["armor"]:
            player["inventory"].append(comp["equip"]["armor"])
            print_slow(f"卸下了【{comp['equip']['armor']['name']}】")
            comp["equip"]["armor"] = None
        else:
            print_slow("该伙伴没有装备防具。")
    else:
        return
    input("回车返回")
# ===================== 角色状态面板 =====================
def status_panel():
    atk, df, maxhp = calc_total_stats()
    print_slow("\n===== 📊 角色状态 =====")
    print_slow(f"【主角】{player['name']}  Lv.{player.get('level', 1)}")
    print_slow(f"经验：{player.get('exp', 0)} / {player.get('next_exp', 100)}")
    print_slow(f"HP：{player['hp']}/{maxhp}   MP：{player['mp']}/{player['max_mp']}")
    print_slow(f"攻击：{atk}   防御：{df}")
    print_slow(f"金币：{player['gold']}")
    w = player["equip"]["weapon"]["name"] if player["equip"]["weapon"] else "无"
    a = player["equip"]["armor"]["name"] if player["equip"]["armor"] else "无"
    cloth = player["wearing"].get("player")
    cloth_name = clothes_data[cloth]["name"] if cloth else "无"
    print_slow(f"武器：{w} | 防具：{a} | 服装：{cloth_name}")
    print_slow("\n【女主羁绊】")
    for hid, h in heroine_def.items():
        aff = player["affection"].get(hid, 0)
        worn = player["wearing"].get(hid)
        worn_name = clothes_data[worn]["name"] if worn else "无"
        print_slow(f"◆ {h['name']}（{h['role']}）好感:{aff} | {affection_stage(hid, aff)}")
        print_slow(f"    羁绊：{h['buff_desc']} | 当前服装：{worn_name}")
    print_slow("\n【伙伴队伍】")
    if not player["team"]:
        print_slow("（暂无伙伴，去和伙伴对话接取招募任务）")
    for cid in player["team"]:
        comp = player["companions"][cid]
        cmax, catk, cdef = calc_companion_stats(cid)
        w = comp["equip"]["weapon"]["name"] if comp["equip"]["weapon"] else "无"
        a = comp["equip"]["armor"]["name"] if comp["equip"]["armor"] else "无"
        lv = comp.get("level", 1)
        print_slow(f"◆ {comp['name']} Lv.{lv} | HP:{comp['current_hp']}/{cmax} MP:{comp['current_mp']}/{comp['base_mp']}")
        print_slow(f"    ATK:{catk} DEF:{cdef} | 武器:{w} 防具:{a} | 好感:{comp['affection']}")
    input("\n回车返回")
# =====================【B道具商店函数】 =====================
def item_shop():
    print_slow("\n===== 🛒道具商店 =====")
    for item_key, item in shop_item_data.items():
        print_slow(f"{item_key}: {item['name']} | {item['desc']} | {item['price']}金币")
    print_slow("输入物品ID购买，0离开")
    buy_key = input(">>> ")
    if buy_key == "0":
        return
    if buy_key in shop_item_data:
        buy_item = shop_item_data[buy_key]
        if player["gold"] >= buy_item["price"]:
            player["gold"] -= buy_item["price"]
            player["inventory"].append(buy_item.copy())
            print_slow(f"✅购买成功：{buy_item['name']}，放入背包！")
        else:
            print_slow("❌金币不足！")
    else:
        print_slow("物品ID不存在！")
# =====================【扩展2：托伦锻造系统】 =====================
def forge_system():
    if "toren" not in player["team"]:
        print_slow("❌托伦必须在队伍中才能开启锻造！先招募托伦。")
        input()
        return
    print_slow("\n===== 🔨托伦锻造工坊 =====")
    print_slow("1.铁剑（铁矿石x2）")
    print_slow("2.皮甲（铁矿石x1）")
    print_slow("3.钢剑（钢锭x2）")
    print_slow("4.锁子甲（钢锭x2）")
    print_slow("0 返回")
    opt = input(">>> ")
    iron_count = sum(1 for x in player["inventory"] if x["name"] == "铁矿石")
    steel_count = sum(1 for x in player["inventory"] if x["name"] == "钢锭")
    print_slow(f"背包矿石：铁矿石 {iron_count} | 钢锭 {steel_count}")
    craft_item = None
    consume_iron = 0
    consume_steel = 0
    if opt == "1":
        craft_item = shop_item_data["iron_sword"].copy()
        consume_iron = 2
    elif opt == "2":
        craft_item = shop_item_data["leather_armor"].copy()
        consume_iron = 1
    elif opt == "3":
        craft_item = shop_item_data["steel_sword"].copy()
        consume_steel = 2
    elif opt == "4":
        craft_item = shop_item_data["chain_armor"].copy()
        consume_steel = 2
    elif opt == "0":
        return
    else:
        print_slow("无效选项")
        return
    if iron_count >= consume_iron and steel_count >= consume_steel:
        for _ in range(consume_iron):
            for idx, item in enumerate(player["inventory"]):
                if item["name"] == "铁矿石":
                    player["inventory"].pop(idx)
                    break
        for _ in range(consume_steel):
            for idx, item in enumerate(player["inventory"]):
                if item["name"] == "钢锭":
                    player["inventory"].pop(idx)
                    break
        player["inventory"].append(craft_item)
        print_slow(f"✅锻造成功！托伦打造出【{craft_item['name']}】！")
    else:
        print_slow("材料不足，无法锻造！")
    input("回车返回")
# =====================【D 全地图NPC对话系统】 =====================
def _npc_action(npc_id, npc):
    """NPC特殊交互统一处理：商店 / 解锁场景 / 一次性祝福治疗"""
    action = npc.get("action")
    if not action:
        return
    if action == "shop":
        item_shop()
        return
    # 场景解锁类（幂等，靠解锁标记判定）
    if action == "unlock_ruin":
        if not player["ruin_unlock"]:
            player["ruin_unlock"] = True
            print_slow("🗺️老猎人告诉了你遗迹的位置，古老遗迹已解锁！")
        return
    if action == "unlock_snow":
        if not player["snow_unlock"]:
            player["snow_unlock"] = True
            print_slow("🗺️考古学家告诉了你雪原的方位，雪原已解锁！")
        return
    if action == "unlock_harbor":
        if not player["harbor_unlock"]:
            player["harbor_unlock"] = True
            print_slow("🗺️雪原猎人指出了东边港湾的位置，港湾已解锁！")
        return
    if action == "unlock_graveyard":
        if not player["graveyard_unlock"]:
            player["graveyard_unlock"] = True
            print_slow("🗺️老船长告诉了你墓园的方位，墓园已解锁！")
        return
    if action == "unlock_dragon":
        if not player["dragon_unlock"]:
            player["dragon_unlock"] = True
            print_slow("🗺️守墓人揭示了通往龙域的道路，龙域已解锁！")
        return
    # 祝福/治疗类（一次性）
    if action in ("bless_heal", "bless_mp", "bless_def", "bless_all", "heal_team"):
        player.setdefault("npc_once", {})
        if player["npc_once"].get(npc_id):
            print_slow(f"（{npc['name']}的帮助只能生效一次，无法再次触发。）")
            return
        player["npc_once"][npc_id] = True
        if action == "bless_heal":
            player["hp"] = calc_total_stats()[2]
            print_slow("🌿树之精灵赐予你自然祝福，生命完全恢复！")
        elif action == "bless_mp":
            player["mp"] = player["max_mp"]
            print_slow("📖幽灵学者为你恢复了全部魔力！")
        elif action == "bless_def":
            player["base_defense"] += 2
            print_slow("❄️雪女祝福了你，防御力永久+2！")
        elif action == "bless_all":
            player["hp"] = calc_total_stats()[2]
            player["mp"] = player["max_mp"]
            player["base_attack"] += 3
            print_slow("🐉龙族长老赐予你龙之祝福：HP/MP回满，攻击力永久+3！")
        elif action == "heal_team":
            player["hp"] = calc_total_stats()[2]
            player["mp"] = player["max_mp"]
            for cid in player["companions"]:
                comp = player["companions"][cid]
                chp, _, _ = calc_companion_stats(cid)
                comp["current_hp"] = chp
                comp["current_mp"] = comp["base_mp"]
            print_slow("✨亡灵牧师施展圣光，全队HP/MP恢复！")
def talk_npc():
    """按当前场景列出可互动NPC，对话+好感+一次性赠礼+特殊交互"""
    sid = player["location"]
    avail = [nid for nid, npc in npc_data.items() if npc.get("scene") == sid]
    if not avail:
        print_slow("❌这里没有可以互动的NPC！")
        input()
        return
    print_slow(f"\n===== 👥 【{scene_data[sid]['name']}】可以互动的人 =====")
    for i, nid in enumerate(avail):
        print_slow(f"{i+1}. {npc_data[nid]['name']}")
    print_slow("0. 返回")
    sel = input(">>> ")
    if not sel.isdigit() or int(sel) == 0:
        return
    si = int(sel) - 1
    if si < 0 or si >= len(avail):
        print_slow("序号无效！")
        return
    npc_id = avail[si]
    npc = npc_data[npc_id]
    print_slow(f"\n【{npc['name']}】")
    # 动态对话：根据进度切换不同台词
    if npc_id == "elder" and player["moonflower_done"]:
        dialog = npc.get("dialog_after_moonflower", npc["dialog"])
    elif npc_id == "hunter" and player["ruin_unlock"]:
        dialog = npc.get("dialog_after_ruin", npc["dialog"])
    elif npc_id == "merchant" and player["gold"] > 1000:
        dialog = npc.get("dialog_rich", npc["dialog"])
    else:
        dialog = npc["dialog"]
    for line in dialog:
        print_slow(f"> {line}")
        time.sleep(0.6)
    # NPC好感度自然增长
    if "npc_affection" not in player:
        player["npc_affection"] = {}
    player["npc_affection"][npc_id] = player["npc_affection"].get(npc_id, 0) + 2
    print_slow(f"（{npc['name']}对你的好感度 +2，当前 {player['npc_affection'][npc_id]}）")
    # 一次性赠礼 / 金币奖励
    if npc.get("once"):
        if npc.get("gift_item"):
            gk = npc["gift_item"]
            if gk in shop_item_data and not player.setdefault("npc_gift_got", {}).get(npc_id):
                player["inventory"].append(shop_item_data[gk].copy())
                player["npc_gift_got"][npc_id] = True
                print_slow(f"🎁{npc['name']}赠送了你【{shop_item_data[gk]['name']}】！")
        if npc.get("reward_gold") and not player.setdefault("npc_gift_got", {}).get(npc_id + "_gold"):
            player["gold"] += npc["reward_gold"]
            player["npc_gift_got"][npc_id + "_gold"] = True
            print_slow(f"💰获得 {npc['reward_gold']} 金币！")
    # 特殊交互
    _npc_action(npc_id, npc)
    # 村长月光花支线接取
    if npc_id == "elder" and not player["quest_moonflower"] and not player["moonflower_done"]:
        print_slow("\n是否接受月光花支线任务？1接受，2拒绝")
        pick = input(">>> ")
        if pick == "1":
            player["quest_moonflower"] = True
            print_slow("📜接取支线任务【月光花净化泉水】！前往森林寻找月光花。")
    input("\n按回车返回")
# =====================【内置修改器（含好感度）】 =====================
def cheat_mod():
    print_slow("\n===== 🛠️内置修改器 =====")
    print_slow("1.获得全部商店道具")
    print_slow("2.获得全部服装")
    print_slow("3.金币+99999")
    print_slow("4.主角HP/MP回满，属性拉满")
    print_slow("5.解锁全部场景")
    print_slow("6.添加任务道具：古老钥匙、铁矿石")
    print_slow("7.全部伙伴好感度+50")
    print_slow("8.三位女主好感度+100")
    print_slow("9.全部NPC好感度+100")
    print_slow("10.所有伙伴立即加入队伍")
    print_slow("11.主角等级+5")
    print_slow("0 返回")
    opt = input(">>> ")
    if opt == "1":
        for k, v in shop_item_data.items():
            player["inventory"].append(v.copy())
        print_slow("✅全部武器、防具、消耗品、材料、礼物加入背包！")
    elif opt == "2":
        for cid in clothes_data:
            if cid not in player["owned_clothes"]:
                player["owned_clothes"].append(cid)
        print_slow("✅全部服装已收入服装仓库！")
    elif opt == "3":
        player["gold"] += 99999
        print_slow(f"✅金币+99999，当前金币：{player['gold']}")
    elif opt == "4":
        player["max_hp"] = 999
        player["hp"] = 999
        player["max_mp"] = 999
        player["mp"] = 999
        player["base_attack"] = 99
        player["base_defense"] = 99
        print_slow("✅主角属性强化完成，HP/MP回满！")
    elif opt == "5":
        player["cave_unlock"] = True
        player["ruin_unlock"] = True
        player["snow_unlock"] = True
        player["harbor_unlock"] = True
        player["graveyard_unlock"] = True
        player["dragon_unlock"] = True
        print_slow("✅所有场景全部解锁！")
    elif opt == "6":
        player["inventory"].append({"name":"古老钥匙","desc":"洞穴大门钥匙","type":"quest"})
        player["inventory"].append({"name":"优质铁矿石","desc":"托伦任务需要的矿石","type":"quest"})
        player["have_iron_ore"] = True
        player["has_key"] = True
        print_slow("✅古老钥匙、铁矿石添加成功！")
    elif opt == "7":
        for cid, comp in player["companions"].items():
            comp["affection"] += 50
        print_slow("✅全部伙伴好感度+50！")
    elif opt == "8":
        for k in player["affection"]:
            player["affection"][k] += 100
        print_slow(f"✅三位女主好感度+100！当前：{player['affection']}")
    elif opt == "9":
        if "npc_affection" not in player:
            player["npc_affection"] = {"elder":0,"hunter":0,"merchant":0}
        for k in player["npc_affection"]:
            player["npc_affection"][k] += 100
        print_slow(f"✅全部NPC好感度+100！当前：{player['npc_affection']}")
    elif opt == "10":
        for cid, comp in player["companions"].items():
            if not comp["recruited"]:
                comp["recruited"] = True
            if cid not in player["team"]:
                player["team"].append(cid)
        print_slow(f"✅全部伙伴已加入队伍！当前队伍：{[player['companions'][c]['name'] for c in player['team']]}")
    elif opt == "11":
        for _ in range(5):
            player["level"] += 1
            player["max_hp"] += 15
            player["max_mp"] += 8
            player["base_attack"] += 3
            player["base_defense"] += 2
            player["next_exp"] = int(player["next_exp"] * 1.5)
        player["hp"] = player["max_hp"]
        player["mp"] = player["max_mp"]
        print_slow(f"✅主角等级+5，当前 Lv.{player['level']}！")
    else:
        print_slow("无效选项")
    input("回车返回")
# ===================== 场景移动函数 =====================
def move_scene():
    print_slow("\n===== 🗺️场景移动 =====")
    scene_map_key = {
        "1":"forest_entrance",
        "2":"village",
        "3":"cave",
        "4":"ruin",
        "5":"snow",
        "6":"harbor",
        "7":"graveyard",
        "8":"dragon_unlock"
    }
    for num, sid in scene_map_key.items():
        s = scene_data[sid]
        unlock_tag = "✅已解锁"
        if sid == "cave" and not player["cave_unlock"]:
            unlock_tag = "🔒未解锁"
        elif sid == "ruin" and not player["ruin_unlock"]:
            unlock_tag = "🔒未解锁"
        elif sid == "snow" and not player["snow_unlock"]:
            unlock_tag = "🔒未解锁"
        elif sid == "harbor" and not player["harbor_unlock"]:
            unlock_tag = "🔒未解锁"
        elif sid == "graveyard" and not player["graveyard_unlock"]:
            unlock_tag = "🔒未解锁"
        elif sid == "dragon_unlock" and not player["dragon_unlock"]:
            unlock_tag = "🔒未解锁"
        print_slow(f"{num}. {s['name']} | {unlock_tag}")
    print_slow("输入编号切换场景，0返回")
    opt = input(">>> ")
    if opt == "0":
        return
    if opt not in scene_map_key:
        print_slow("无效编号")
        return
    target_scene = scene_map_key[opt]
    lock = False
    if target_scene == "cave" and not player["cave_unlock"]: lock = True
    if target_scene == "ruin" and not player["ruin_unlock"]: lock = True
    if target_scene == "snow" and not player["snow_unlock"]: lock = True
    if target_scene == "harbor" and not player["harbor_unlock"]: lock = True
    if target_scene == "graveyard" and not player["graveyard_unlock"]: lock = True
    if target_scene == "dragon_unlock" and not player["dragon_unlock"]: lock = True
    if lock:
        print_slow("❌这个区域尚未解锁，无法前往！")
        return
    player["location"] = target_scene
    print_slow(f"✅你来到了【{scene_data[target_scene]['name']}】：{scene_data[target_scene]['desc']}")
# ===================== 存档读档 =====================
def save_game():
    save_data = player
    with open("save.json", "w", encoding="utf-8") as f:
        json.dump(save_data, f, ensure_ascii=False, indent=2)
    print_slow("💾存档成功，已保存到 save.json")
def load_game():
    if not os.path.exists("save.json"):
        print_slow("❌没有找到存档文件！")
        return
    with open("save.json", "r", encoding="utf-8") as f:
        loaded = json.load(f)
    def fill_dict(base, src):
        for k in base:
            if k not in src:
                src[k] = base[k]
            if isinstance(base[k], dict) and isinstance(src.get(k), dict):
                fill_dict(base[k], src[k])
    fill_dict(player, loaded)
    for cid, comp in loaded["companions"].items():
        comp.setdefault("current_hp", comp["base_hp"])
        comp.setdefault("current_mp", comp["base_mp"])
        comp.setdefault("level", 1)
        comp.setdefault("exp", 0)
        comp.setdefault("recruited", False)
        comp.setdefault("affection", 0)
        comp.setdefault("equip", {"weapon":None,"armor":None})
    loaded.setdefault("heroine_confess", {"lina":False,"ella":False,"sella":False})
    loaded.setdefault("npc_once", {})
    loaded.setdefault("npc_gift_got", {})
    player.clear()
    player.update(loaded)
    print_slow("📂读档成功！旧存档缺失字段自动补齐")
# ===================== 战斗系统 =====================
def battle(monster_id):
    m = monsters[monster_id]
    monster_hp = m["hp"]
    print_slow(f"\n【战斗开始！敌人：{m['name']}】")
    participated_companions = []
    while True:
        player_atk, player_def, player_maxhp = calc_total_stats()
        defending = False
        print(f"\n===== 战斗状态 =====")
        print(f"{m['name']} HP:{monster_hp}")
        print(f"【{player['name']}】Lv.{player.get('level',1)} HP: {player['hp']}/{player_maxhp} | MP:{player['mp']}/{player['max_mp']} 攻击:{player_atk} 防御:{player_def}")
        for cid in player["team"]:
            comp = player["companions"][cid]
            chp, catk, cdef = calc_companion_stats(cid)
            status = "【倒地】" if comp["current_hp"] <= 0 else ""
            print(f"【{comp['name']}】{status} HP:{comp['current_hp']}/{chp} MP:{comp['current_mp']}/{comp['base_mp']} | ATK:{catk} DEF:{cdef}")
        print("\n1.主角攻击  2.背包  3.逃跑  4.全队进攻  5.主角技能  6.伙伴释放技能  7.防御  8.使用道具")
        choice = input(">>> ")
        if choice == "1":
            damage = max(1, player_atk - random.randint(0, 3))
            monster_hp -= damage
            print_slow(f"你发起攻击，造成 {damage} 点伤害！")
        elif choice == "5":
            print_slow("\n===== 主角技能列表 =====")
            for sid in player["skills"]:
                sk = skill_data[sid]
                print_slow(f"{sid} | {sk['name']} MP消耗:{sk['mp_cost']} | {sk['desc']}")
            sk_id = input("输入技能ID释放，0取消 >>> ")
            if sk_id == "0":
                continue
            if sk_id not in skill_data or sk_id not in player["skills"]:
                print_slow("技能不存在！")
                continue
            sk = skill_data[sk_id]
            if player["mp"] < sk["mp_cost"]:
                print_slow("魔力不足！")
                continue
            player["mp"] -= sk["mp_cost"]
            if "damage" in sk:
                dmg = sk["damage"]
                monster_hp -= dmg
                print_slow(f"✨释放【{sk['name']}】！造成 {dmg} 伤害！")
            if "heal" in sk:
                # 女主羁绊：艾拉（好感度/10）提升治愈术效果
                heal_amt = sk["heal"] + player["affection"].get("ella", 0) // 10
                player["hp"] = min(player_maxhp, player["hp"] + heal_amt)
                print_slow(f"✨释放【{sk['name']}】！恢复 {heal_amt} 生命值！")
        elif choice == "6":
            print_slow("\n===== 选择队伍中伙伴释放技能 =====")
            alive_team = []
            for idx, cid in enumerate(player["team"]):
                comp = player["companions"][cid]
                if comp["current_hp"] > 0:
                    alive_team.append(cid)
                    print_slow(f"{len(alive_team)}. {comp['name']}")
            if len(alive_team) == 0:
                print_slow("队伍伙伴全部倒地！")
                continue
            sel_idx = int(input("输入伙伴序号，0取消 >>> ")) - 1
            if sel_idx < 0:
                continue
            if sel_idx >= len(alive_team):
                print_slow("序号无效！")
                continue
            target_cid = alive_team[sel_idx]
            comp = player["companions"][target_cid]
            skill_id = comp["skill"]
            sk = companion_skill_data[skill_id]
            if comp["current_mp"] < sk["mp_cost"]:
                print_slow(f"{comp['name']}魔力不足！")
                continue
            comp["current_mp"] -= sk["mp_cost"]
            print_slow(f"✨{comp['name']}释放【{sk['name']}】！")
            if "damage" in sk:
                monster_hp -= sk["damage"]
                print_slow(f"造成 {sk['damage']} 点伤害！")
            if "heal" in sk:
                heal_amt = sk["heal"]
                heal_target = random.choice(alive_team)
                heal_comp = player["companions"][heal_target]
                h_max, _, _ = calc_companion_stats(heal_target)
                heal_comp["current_hp"] = min(h_max, heal_comp["current_hp"] + heal_amt)
                print_slow(f"恢复{heal_comp['name']}{heal_amt}血量！")
            if target_cid not in participated_companions:
                participated_companions.append(target_cid)
        elif choice == "4":
            print_slow("=== 队友协同进攻！===")
            for cid in player["team"]:
                comp = player["companions"][cid]
                if comp["current_hp"] <= 0:
                    print_slow(f"{comp['name']}已经倒地，无法行动！")
                    continue
                chp, catk, cdef = calc_companion_stats(cid)
                dmg = max(1, catk - random.randint(0, 2))
                monster_hp -= dmg
                print_slow(f"{comp['name']}出手，造成{dmg}伤害！")
                if cid not in participated_companions:
                    participated_companions.append(cid)
        elif choice == "2":
            inventory_page()
            continue
        elif choice == "3":
            if random.random() > 0.5:
                print_slow("逃跑成功！")
                return False
            else:
                print_slow("逃跑失败！怪物抓住空隙发动攻击！")
        elif choice == "7":
            defending = True
            regen = max(3, player["max_mp"] // 10)
            player["mp"] = min(player["max_mp"], player["mp"] + regen)
            print_slow(f"你摆出防御姿态，恢复 {regen} 点魔力。（本回合受到的伤害减半）")
        elif choice == "8":
            usable = [(i, it) for i, it in enumerate(player["inventory"]) if it["type"] == "consume"]
            if not usable:
                print_slow("没有可用的消耗品！")
                continue
            print_slow("\n===== 使用道具 =====")
            for n, (_, it) in enumerate(usable):
                print_slow(f"{n+1}. {it['name']} | {it['desc']}")
            print_slow("0. 取消")
            s = input(">>> ")
            if not s.isdigit() or int(s) == 0:
                continue
            si = int(s) - 1
            if si < 0 or si >= len(usable):
                continue
            real_idx, use_item = usable[si]
            alive_targets = ["player"] + [c for c in player["team"]
                                          if player["companions"][c]["current_hp"] > 0]
            print_slow("选择目标：")
            for n, t in enumerate(alive_targets):
                if t == "player":
                    print_slow(f"{n+1}. {player['name']}（自己）HP:{player['hp']}")
                else:
                    c = player["companions"][t]
                    print_slow(f"{n+1}. {c['name']} HP:{c['current_hp']} MP:{c['current_mp']}")
            ts = input(">>> ")
            if not ts.isdigit():
                continue
            ti = int(ts) - 1
            if ti < 0 or ti >= len(alive_targets):
                continue
            target = alive_targets[ti]
            if target == "player":
                if "hp" in use_item:
                    # 女主羁绊：莉娜（好感度/10）提升道具回血量
                    heal_val = use_item["hp"] + player["affection"].get("lina", 0) // 10
                    player["hp"] = min(player_maxhp, player["hp"] + heal_val)
                    print_slow(f"恢复 {heal_val} HP！")
                if "mp" in use_item:
                    player["mp"] = min(player["max_mp"], player["mp"] + use_item["mp"])
                    print_slow(f"恢复 {use_item['mp']} MP！")
            else:
                comp = player["companions"][target]
                cmax, _, _ = calc_companion_stats(target)
                if "hp" in use_item:
                    comp["current_hp"] = min(cmax, comp["current_hp"] + use_item["hp"])
                    print_slow(f"{comp['name']}恢复 {use_item['hp']} HP！")
                if "mp" in use_item:
                    comp["current_mp"] = min(comp["base_mp"], comp["current_mp"] + use_item["mp"])
                    print_slow(f"{comp['name']}恢复 {use_item['mp']} MP！")
            player["inventory"].pop(real_idx)
        else:
            print_slow("无效输入，请输入1~8")
            continue
        # 怪物死亡判定
        if monster_hp <= 0:
            print_slow(f"你击败了{m['name']}！获得{m['reward_gold']}金币！")
            player["gold"] += m["reward_gold"]
            exp_gain = m.get("exp", max(5, m["hp"] // 3))
            gain_exp(exp_gain)
            for cid in player["team"]:
                gain_companion_exp(cid, max(3, exp_gain // 2))
            drop_item_key = random.choice(m["drop_table"])
            if drop_item_key is not None:
                drop_item = shop_item_data[drop_item_key].copy()
                player["inventory"].append(drop_item)
                print_slow(f"🎁怪物掉落：{drop_item['name']}！")
            if monster_id == "demon":
                player["game_over"] = True
            for cid in participated_companions:
                player["companions"][cid]["affection"] += 3
            return True
        # 怪物回合
        targets = ["player"]
        for cid in player["team"]:
            if player["companions"][cid]["current_hp"] > 0:
                targets.append(cid)
        target = random.choice(targets)
        if target == "player":
            raw = max(1, m["attack"] - player_def)
            if defending:
                dmg = max(1, raw // 2)
                print_slow(f"\n{m['name']}攻击了你，防御姿态减半伤害，受到{dmg}点伤害！")
            else:
                dmg = raw
                print_slow(f"\n{m['name']}攻击了你，受到{dmg}点伤害！")
            player["hp"] -= dmg
            if player["hp"] <= 0:
                print_slow("你被打倒了...游戏结束")
                player["game_over"] = True
                return False
        else:
            comp = player["companions"][target]
            chp, catk, cdef = calc_companion_stats(target)
            dmg = max(1, m["attack"] - cdef)
            comp["current_hp"] -= dmg
            print_slow(f"\n{m['name']}攻击{comp['name']}，造成{dmg}伤害！")
            if comp["current_hp"] <= 0:
                comp["current_hp"] = 0
                print_slow(f"{comp['name']}倒地了！本场战斗不能继续行动！")
# ===================== 探索场景 =====================
def explore_scene():
    sid = player["location"]
    s = scene_data[sid]
    print_slow(f"\n=====探索【{s['name']}】=====")
    print_slow(s["desc"])
    if sid == "forest_entrance" and player["quest_moonflower"]:
        if random.random() < 0.4:
            player["moonflower_count"] += 1
            print_slow(f"🌸你找到了月光花！当前收集 {player['moonflower_count']}/3")
    if sid == "cave" and not player["have_iron_ore"]:
        print_slow("你在洞穴深处找到了一块珍贵铁矿石！")
        player["have_iron_ore"] = True
        player["inventory"].append({"name":"优质铁矿石","desc":"托伦任务需要的矿石","type":"quest"})
    if sid == "forest_entrance" and player["has_key"] and not player["cave_unlock"]:
        print_slow("你拿出古老钥匙，洞穴大门可以开启了！幽暗洞穴解锁！")
        player["cave_unlock"] = True
    if len(s["can_battle"]) > 0 and random.random() < 0.4:
        enemy = random.choice(s["can_battle"])
        print_slow(f"⚠️遭遇怪物：{monsters[enemy]['name']}！")
        battle(enemy)
    else:
        print_slow("四处搜寻，没有发现危险。")
    check_quest_complete()
    input("回车返回")
# ===================== 主菜单 =====================
# ========================================================================
#            第二部分：图形界面 (Tkinter)
# ========================================================================
# -*- coding: utf-8 -*-
"""
奇幻文字RPG —— 图形化界面版 (Tkinter)
=====================================
运行方式：  python rpg_gui.py
设计说明
--------
本文件是【单文件完整版】：游戏数据、数值逻辑与图形界面全部包含在
同一个文件里，不需要任何其他 .py 文件即可运行。
游戏逻辑的 print_slow 输出会被重定向到界面下方的"冒险日志"面板。
"""
import os
import re
import sys
import copy
import json
import random
import tkinter as tk
from tkinter import ttk, simpledialog, messagebox
# ================= 复用核心数据与数值逻辑 =================
try:
    from PIL import Image, ImageDraw, ImageFont, ImageTk
    HAS_PIL = True
except Exception:
    HAS_PIL = False
# ================= 主题配色 =================
BG        = "#12121a"
PANEL     = "#1b1b26"
PANEL2    = "#23232f"
PANEL3    = "#2c2c3a"
BORDER    = "#3a3a4d"
FG        = "#e6e6f0"
FG_DIM    = "#9a9ab0"
GOLD      = "#d4af37"
HP_COLOR  = "#d9534f"
MP_COLOR  = "#4a90d9"
EXP_COLOR = "#6ab04c"
ACCENT    = "#7c5cff"
ACCENT_D  = "#5b3fd6"
DANGER    = "#e05555"
OK_COLOR  = "#4caf7d"
FONT     = ("Microsoft YaHei UI", 10)
FONT_B   = ("Microsoft YaHei UI", 10, "bold")
FONT_T   = ("Microsoft YaHei UI", 15, "bold")
FONT_S   = ("Microsoft YaHei UI", 9)
FONT_LOG = ("Microsoft YaHei UI", 9)
# 各场景横幅渐变色
SCENE_COLORS = {
    "forest_entrance": ((24, 66, 40), (78, 150, 88)),
    "village":         ((88, 54, 24), (196, 142, 72)),
    "cave":            ((22, 20, 34), (74, 68, 108)),
    "ruin":            ((20, 52, 56), (92, 148, 148)),
    "snow":            ((54, 78, 104), (198, 220, 240)),
    "harbor":          ((14, 46, 78), (66, 138, 190)),
    "graveyard":       ((34, 22, 48), (108, 78, 148)),
    "dragon_unlock":   ((64, 14, 14), (188, 68, 48)),
}
# 清理核心逻辑输出里的 emoji（Tk 字体常无法显示，会变成方块）
_EMOJI_RE = re.compile(
    "["
    "\U0001F000-\U0001FAFF"
    "\U00002600-\U000027BF"
    "\U00002B00-\U00002BFF"
    "\U0000FE00-\U0000FE0F"
    "\U0001F1E6-\U0001F1FF"
    "\U0000200D"
    "]+",
    flags=re.UNICODE,
)
def clean(text):
    """去掉 emoji，让核心逻辑的中文消息在 Tk 里正常显示"""
    return _EMOJI_RE.sub("", str(text)).strip()
def stage_text(hid, aff):
    """关系阶段文字（去掉核心逻辑里的 emoji，避免 Tk 显示成方块）"""
    return clean(affection_stage(hid, aff))
# ================= 高 DPI 适配 =================
def _enable_dpi_awareness():
    """让窗口在高分屏上按物理分辨率渲染，避免 Windows 位图拉伸导致的模糊。
    必须在创建任何 Tk 窗口之前调用。"""
    try:
        import ctypes
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)      # 系统 DPI 感知
        except Exception:
            ctypes.windll.user32.SetProcessDPIAware()
    except Exception:
        pass
_enable_dpi_awareness()
SCALE = 1.0        # 由 GameApp 在窗口创建后按实际 DPI 设定
def px(n):
    """把设计稿像素换算成当前 DPI 下的实际像素"""
    return int(round(n * SCALE))
# ================= 日志重定向钩子 =================
_APP = None
_LOG_BACKUP = []
def _log_sink(text, delay=0.03):
    """替换 print_slow，把核心逻辑的消息送进 GUI 日志面板"""
    if _APP is not None:
        _APP.log(clean(text))
    else:
        _LOG_BACKUP.append(clean(text))
print_slow = _log_sink
# 保存一份全新存档快照，用于"新游戏"
INITIAL_STATE = copy.deepcopy(player)
# ================= 通用小部件 =================
class StatBar(tk.Canvas):
    """带文字的彩色进度条（HP / MP / 经验）"""
    def __init__(self, parent, width=170, height=16, color=HP_COLOR, label=""):
        width, height = px(width), px(height)
        super().__init__(parent, width=width, height=height, bg=PANEL,
                         highlightthickness=0, bd=0)
        # 注意：不能用 self._w / self._h，那是 tkinter 内部保存控件路径名的属性
        self._barw = width
        self._barh = height
        self._color = color
        self._label = label
        self._fill = self.create_rectangle(0, 0, 0, height, fill=color, outline="")
        self._text = self.create_text(width // 2, height // 2, text="", fill="#ffffff",
                                      font=("Microsoft YaHei UI", 8, "bold"))
    def set(self, ratio, text):
        ratio = max(0.0, min(1.0, float(ratio)))
        self.coords(self._fill, 0, 0, self._barw * ratio, self._barh)
        self.itemconfigure(self._text, text=text)
def make_button(parent, text, command, accent=False, danger=False, width=None, font=None):
    bg = ACCENT if accent else (DANGER if danger else PANEL2)
    fg = "#ffffff" if (accent or danger) else FG
    b = tk.Button(parent, text=text, command=command, font=font or FONT,
                  bg=bg, fg=fg, activebackground=ACCENT_D, activeforeground="#ffffff",
                  relief="flat", bd=0, padx=12, pady=7, cursor="hand2")
    if width:
        b.configure(width=width)
    # 悬停高亮
    hover_bg = ACCENT_D if accent else (PANEL3 if not danger else "#c04444")
    def on_enter(_):
        b.configure(bg=hover_bg)
    def on_leave(_):
        b.configure(bg=bg)
    b.bind("<Enter>", on_enter)
    b.bind("<Leave>", on_leave)
    return b
def make_tree(parent, columns, widths, height=12):
    tree = ttk.Treeview(parent, columns=columns, show="headings", height=height)
    for col, w in zip(columns, widths):
        tree.heading(col, text=col)
        tree.column(col, width=px(w), anchor="w")
    return tree
def load_font(size):
    if not HAS_PIL:
        return None
    for path in (r"C:\Windows\Fonts\msyhbd.ttc", r"C:\Windows\Fonts\msyh.ttc",
                 r"C:\Windows\Fonts\simhei.ttf"):
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    try:
        return ImageFont.load_default()
    except Exception:
        return None
def make_banner(scene_id, w=880, h=118):
    """用 Pillow 生成场景渐变横幅（含场景名）"""
    if not HAS_PIL:
        return None
    w, h = px(w), px(h)
    c1, c2 = SCENE_COLORS.get(scene_id, ((30, 30, 44), (84, 84, 116)))
    img = Image.new("RGB", (w, h), c1)
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        col = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=col)
    # 底部压暗，增强文字可读性
    for y in range(h // 2, h):
        t = (y - h // 2) / max(1, h // 2)
        d.line([(0, y), (w, y)], fill=tuple(int(c * (1 - 0.35 * t)) for c in c2))
    try:
        name = scene_data[scene_id]["name"]
        desc = scene_data[scene_id]["desc"]
    except Exception:
        name, desc = scene_id, ""
    f1 = load_font(px(30))
    f2 = load_font(px(14))
    try:
        d.text((px(26), h // 2 - px(12)), name, font=f1, fill=(255, 255, 255), anchor="lm")
        d.text((px(28), h // 2 + px(26)), desc, font=f2, fill=(235, 235, 245), anchor="lm")
    except Exception:
        pass
    return ImageTk.PhotoImage(img)
# ==================================================================
#                          主 应 用
# ==================================================================
class GameApp(tk.Tk):
    def __init__(self, auto_name=None):
        super().__init__()
        global _APP
        _APP = self
        self.p = player          # 唯一游戏状态（核心模块的 player）
        self.current_page = None
        self._banner_ref = None       # 防止横幅图片被回收
        self.bt = None                # 战斗状态
        self.title("奇幻文字RPG · 图形版")
        # 依据实际 DPI 设定全局缩放，保证高分屏下尺寸与字体比例一致
        global SCALE
        try:
            SCALE = max(1.0, self.winfo_fpixels("1i") / 96.0)
        except Exception:
            SCALE = 1.0
        self.geometry(f"{px(1200)}x{px(780)}")
        self.minsize(px(1040), px(680))
        self.configure(bg=BG)
        self._setup_style()
        self._build_layout()
        # 新游戏：输入名字
        name = auto_name or simpledialog.askstring("冒险开始", "请输入你的冒险者名字：",
                                                   initialvalue="冒险者", parent=self)
        if not name:
            name = "冒险者"
        self._new_game(name)
        self.show_page("explore")
        self.protocol("WM_DELETE_WINDOW", self.destroy)
    # ---------------- 样式 ----------------
    def _setup_style(self):
        st = ttk.Style(self)
        try:
            st.theme_use("clam")
        except Exception:
            pass
        st.configure("Treeview", background=PANEL2, fieldbackground=PANEL2,
                     foreground=FG, rowheight=26, borderwidth=0, font=FONT_S)
        st.configure("Treeview.Heading", background=PANEL3, foreground=GOLD,
                     relief="flat", font=FONT_S)
        st.map("Treeview", background=[("selected", ACCENT)],
               foreground=[("selected", "#ffffff")])
        st.configure("TScrollbar", background=PANEL2, troughcolor=BG,
                     bordercolor=BG, arrowcolor=FG_DIM)
    # ---------------- 整体布局 ----------------
    def _build_layout(self):
        # 顶部状态栏
        self.header = tk.Frame(self, bg=PANEL, height=px(76))
        self.header.pack(side="top", fill="x")
        self.header.pack_propagate(False)
        self._build_header()
        # 底部日志
        self.logpanel = tk.Frame(self, bg=PANEL, height=px(150))
        self.logpanel.pack(side="bottom", fill="x")
        self.logpanel.pack_propagate(False)
        self._build_log()
        # 主体：左侧导航 + 右侧内容
        self.body = tk.Frame(self, bg=BG)
        self.body.pack(side="top", fill="both", expand=True)
        self.sidebar = tk.Frame(self.body, bg=PANEL, width=px(168))
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)
        self._build_sidebar()
        self.content = tk.Frame(self.body, bg=BG)
        self.content.pack(side="right", fill="both", expand=True)
    def _build_header(self):
        left = tk.Frame(self.header, bg=PANEL)
        left.pack(side="left", padx=14, pady=8)
        self.lbl_name = tk.Label(left, text="", font=FONT_T, bg=PANEL, fg=GOLD)
        self.lbl_name.pack(anchor="w")
        self.lbl_loc = tk.Label(left, text="", font=FONT_S, bg=PANEL, fg=FG_DIM)
        self.lbl_loc.pack(anchor="w")
        mid = tk.Frame(self.header, bg=PANEL)
        mid.pack(side="left", padx=18, pady=6)
        self.bar_hp = StatBar(mid, 190, 16, HP_COLOR)
        self.bar_hp.pack(anchor="w", pady=2)
        self.bar_mp = StatBar(mid, 190, 16, MP_COLOR)
        self.bar_mp.pack(anchor="w", pady=2)
        mid2 = tk.Frame(self.header, bg=PANEL)
        mid2.pack(side="left", padx=10, pady=6)
        self.bar_exp = StatBar(mid2, 190, 16, EXP_COLOR)
        self.bar_exp.pack(anchor="w", pady=2)
        self.lbl_stat = tk.Label(mid2, text="", font=FONT_S, bg=PANEL, fg=FG_DIM)
        self.lbl_stat.pack(anchor="w", pady=2)
        right = tk.Frame(self.header, bg=PANEL)
        right.pack(side="right", padx=16)
        self.lbl_gold = tk.Label(right, text="", font=("Microsoft YaHei UI", 13, "bold"),
                                 bg=PANEL, fg=GOLD)
        self.lbl_gold.pack(anchor="e")
    def _build_log(self):
        top = tk.Frame(self.logpanel, bg=PANEL)
        top.pack(fill="x")
        tk.Label(top, text="冒险日志", font=FONT_S, bg=PANEL, fg=GOLD).pack(side="left", padx=10, pady=2)
        make_button(top, "清空", self._clear_log, width=6, font=FONT_S).pack(side="right", padx=6, pady=2)
        wrap = tk.Frame(self.logpanel, bg=PANEL)
        wrap.pack(fill="both", expand=True, padx=6, pady=(0, 6))
        sb = ttk.Scrollbar(wrap)
        sb.pack(side="right", fill="y")
        self.logtext = tk.Text(wrap, bg="#0e0e15", fg=FG, font=FONT_LOG, relief="flat",
                               wrap="word", yscrollcommand=sb.set, state="disabled",
                               padx=8, pady=4)
        self.logtext.pack(side="left", fill="both", expand=True)
        sb.configure(command=self.logtext.yview)
        self.logtext.tag_configure("ok", foreground=OK_COLOR)
        self.logtext.tag_configure("bad", foreground=DANGER)
        self.logtext.tag_configure("warn", foreground="#e0a94a")
        self.logtext.tag_configure("gold", foreground=GOLD)
        self.logtext.tag_configure("dim", foreground=FG_DIM)
    def _build_sidebar(self):
        tk.Label(self.sidebar, text="菜  单", font=FONT_B, bg=PANEL, fg=FG_DIM).pack(pady=(12, 6))
        items = [
            ("explore",   "探索场景"),
            ("move",      "场景移动"),
            ("inventory", "背包"),
            ("shop",      "道具商店"),
            ("clothes",   "服装店"),
            ("heroine",   "女主养成"),
            ("companion", "伙伴管理"),
            ("npc",       "NPC 互动"),
            ("quest",     "任务日志"),
            ("camp",      "营地休息"),
            ("status",    "角色状态"),
            ("save",      "存档 / 读档"),
        ]
        self.nav_buttons = {}
        for key, label in items:
            b = tk.Button(self.sidebar, text=label, font=FONT, bg=PANEL, fg=FG,
                          activebackground=ACCENT, activeforeground="#ffffff",
                          relief="flat", bd=0, anchor="w", padx=18, pady=8,
                          cursor="hand2", command=lambda k=key: self.show_page(k))
            b.pack(fill="x")
            self.nav_buttons[key] = b
    # ---------------- 日志 ----------------
    def log(self, text):
        if not text:
            return
        tag = None
        if any(k in text for k in ("❌", "失败", "不足", "无法", "被打倒", "终止")):
            tag = "bad"
        elif any(k in text for k in ("✅", "🎉", "获得", "成功", "加入", "完成", "恢复")):
            tag = "ok"
        elif any(k in text for k in ("⚠", "遭遇", "解锁")):
            tag = "warn"
        try:
            self.logtext.configure(state="normal")
            self.logtext.insert("end", text + "\n", tag or ())
            self.logtext.see("end")
            self.logtext.configure(state="disabled")
        except Exception:
            pass
    def _clear_log(self):
        self.logtext.configure(state="normal")
        self.logtext.delete("1.0", "end")
        self.logtext.configure(state="disabled")
    # ---------------- 页面切换 ----------------
    def _clear_content(self):
        for w in self.content.winfo_children():
            w.destroy()
    def show_page(self, name):
        self.current_page = name
        for key, b in self.nav_buttons.items():
            b.configure(bg=(ACCENT if key == name else PANEL))
        self._clear_content()
        builder = getattr(self, "page_" + name, None)
        if builder:
            builder()
        self.refresh_header()
    def refresh_header(self):
        p = self.p
        atk, df, mx = calc_total_stats()
        self.lbl_name.configure(text=f"{p['name']}   Lv.{p.get('level', 1)}")
        loc = scene_data[p["location"]]["name"]
        self.lbl_loc.configure(text=f"当前位置：{loc}    攻击 {atk} / 防御 {df}")
        self.bar_hp.set(p["hp"] / max(1, mx), f"HP  {p['hp']} / {mx}")
        self.bar_mp.set(p["mp"] / max(1, p["max_mp"]), f"MP  {p['mp']} / {p['max_mp']}")
        self.bar_exp.set(p.get("exp", 0) / max(1, p.get("next_exp", 100)),
                         f"EXP  {p.get('exp', 0)} / {p.get('next_exp', 100)}")
        self.lbl_stat.configure(
            text=f"金币 {p['gold']}   队伍 {len(p['team'])} 人   背包 {len(p['inventory'])} 件")
        self.lbl_gold.configure(text=f"◆ {p['gold']} G")
    # ---------------- 新游戏 / 存档 ----------------
    def _new_game(self, name):
        snap = copy.deepcopy(INITIAL_STATE)
        self.p.clear()
        self.p.update(snap)
        self.p["name"] = name
        self.p["inventory"].append({"name": "古老钥匙", "desc": "洞穴大门钥匙", "type": "quest"})
        self.p["has_key"] = True
    def do_save(self):
        try:
            with open("save.json", "w", encoding="utf-8") as f:
                json.dump(self.p, f, ensure_ascii=False, indent=2)
            self.log("存档成功，已保存到 save.json")
            messagebox.showinfo("存档", "存档成功！", parent=self)
        except Exception as e:
            self.log(f"存档失败：{e}")
            messagebox.showerror("存档失败", str(e), parent=self)
    def do_load(self):
        if not os.path.exists("save.json"):
            self.log("没有找到存档文件！")
            messagebox.showwarning("读档", "没有找到 save.json 存档文件。", parent=self)
            return
        try:
            load_game()          # 复用核心读档（含旧存档字段补齐）
        except Exception as e:
            self.log(f"读档失败：{e}")
            messagebox.showerror("读档失败", str(e), parent=self)
            return
        # load_game 用 clear+update，self.p 仍是同一对象，引用有效
        self.p = player
        self.show_page("explore")
        self.log("读档成功！")
    # ---------------- 通用：模态选择框 ----------------
    def ask_choice(self, title, options, prompt=""):
        """options: [(显示文本, 返回值)]，返回所选值或 None"""
        dlg = tk.Toplevel(self)
        dlg.title(title)
        dlg.configure(bg=BG)
        dlg.transient(self)
        dlg.grab_set()
        dlg.resizable(False, False)
        tk.Label(dlg, text=title, font=FONT_B, bg=BG, fg=GOLD).pack(padx=20, pady=(16, 4))
        if prompt:
            tk.Label(dlg, text=prompt, font=FONT_S, bg=BG, fg=FG_DIM,
                     wraplength=px(380), justify="left").pack(padx=20, pady=(0, 8))
        result = {"v": None}
        def pick(v):
            result["v"] = v
            dlg.destroy()
        body = tk.Frame(dlg, bg=BG)
        body.pack(fill="both", expand=True, padx=16)
        for label, value in options:
            make_button(body, label, lambda v=value: pick(v), width=44).pack(pady=2, fill="x")
        if not options:
            tk.Label(body, text="（没有可选项）", font=FONT_S, bg=BG, fg=FG_DIM).pack(pady=8)
        make_button(dlg, "取消", dlg.destroy, width=44).pack(padx=16, pady=(10, 16), fill="x")
        self.wait_window(dlg)
        return result["v"]
    # ==================================================================
    #                          页 面：探索
    # ==================================================================
    def page_explore(self):
        sid = self.p["location"]
        # 场景横幅
        photo = make_banner(sid)
        if photo is not None:
            self._banner_ref = photo
            tk.Label(self.content, image=photo, bg=BG).pack(fill="x", padx=14, pady=(14, 6))
        else:
            head = tk.Frame(self.content, bg=PANEL2)
            head.pack(fill="x", padx=14, pady=(14, 6))
            tk.Label(head, text=scene_data[sid]["name"], font=FONT_T,
                     bg=PANEL2, fg=GOLD).pack(anchor="w", padx=16, pady=10)
        # 探索按钮
        bar = tk.Frame(self.content, bg=BG)
        bar.pack(fill="x", padx=14, pady=6)
        make_button(bar, "开始探索", self.do_explore, accent=True,
                    font=("Microsoft YaHei UI", 11, "bold"), width=14).pack(side="left")
        make_button(bar, "移动场景", lambda: self.show_page("move"), width=10).pack(side="left", padx=8)
        make_button(bar, "营地休息", lambda: self.show_page("camp"), width=10).pack(side="left")
        # 两侧信息
        cols = tk.Frame(self.content, bg=BG)
        cols.pack(fill="both", expand=True, padx=14, pady=6)
        # 本场景怪物
        left = tk.Frame(cols, bg=PANEL)
        left.pack(side="left", fill="both", expand=True)
        tk.Label(left, text="出没的怪物", font=FONT_B, bg=PANEL, fg=GOLD).pack(anchor="w", padx=12, pady=(10, 4))
        mons = scene_data[sid]["can_battle"]
        if mons:
            for mid in mons:
                m = monsters[mid]
                row = tk.Frame(left, bg=PANEL)
                row.pack(fill="x", padx=12, pady=1)
                tk.Label(row, text=f"● {m['name']}", font=FONT_S, bg=PANEL, fg=FG,
                         width=10, anchor="w").pack(side="left")
                tk.Label(row, text=f"HP {m['hp']}  攻击 {m['attack']}",
                         font=FONT_S, bg=PANEL, fg=FG_DIM).pack(side="left")
        else:
            tk.Label(left, text="这里是安全区域，没有怪物。", font=FONT_S,
                     bg=PANEL, fg=FG_DIM).pack(anchor="w", padx=12, pady=6)
        # 队伍
        right = tk.Frame(cols, bg=PANEL)
        right.pack(side="left", fill="both", expand=True, padx=(10, 0))
        tk.Label(right, text="随行队伍", font=FONT_B, bg=PANEL, fg=GOLD).pack(anchor="w", padx=12, pady=(10, 4))
        if self.p["team"]:
            for cid in self.p["team"]:
                c = self.p["companions"][cid]
                cmax, catk, cdef = calc_companion_stats(cid)
                row = tk.Frame(right, bg=PANEL)
                row.pack(fill="x", padx=12, pady=2)
                tk.Label(row, text="◆ " + c["name"], font=FONT_S, bg=PANEL, fg=FG,
                         width=8, anchor="w").pack(side="left")
                b = StatBar(row, 120, 12, HP_COLOR)
                b.pack(side="left")
                b.set(c["current_hp"] / max(1, cmax), f"{c['current_hp']}/{cmax}")
        else:
            tk.Label(right, text="暂无伙伴同行，去「伙伴管理」招募吧。", font=FONT_S,
                     bg=PANEL, fg=FG_DIM).pack(anchor="w", padx=12, pady=6)
    def do_explore(self):
        p = self.p
        sid = p["location"]
        s = scene_data[sid]
        self.log(f"—— 探索【{s['name']}】 ——")
        self.log(s["desc"])
        # 月光花
        if sid == "forest_entrance" and p["quest_moonflower"] and random.random() < 0.4:
            p["moonflower_count"] += 1
            self.log(f"你找到了月光花！当前收集 {p['moonflower_count']}/3")
        # 洞穴铁矿石
        if sid == "cave" and not p["have_iron_ore"]:
            self.log("你在洞穴深处找到了一块珍贵铁矿石！")
            p["have_iron_ore"] = True
            p["inventory"].append({"name": "优质铁矿石", "desc": "托伦任务需要的矿石", "type": "quest"})
        # 钥匙开洞
        if sid == "forest_entrance" and p["has_key"] and not p["cave_unlock"]:
            self.log("你拿出古老钥匙，洞穴大门可以开启了！幽暗洞穴解锁！")
            p["cave_unlock"] = True
        check_quest_complete()
        # 遭遇战
        if s["can_battle"] and random.random() < 0.4:
            enemy = random.choice(s["can_battle"])
            self.start_battle(enemy)
            return
        self.log("四处搜寻，没有发现危险。")
        self.refresh_header()
        self.show_page("explore")
    # ==================================================================
    #                          页 面：移动
    # ==================================================================
    def page_move(self):
        tk.Label(self.content, text="场景移动", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16, 2))
        tk.Label(self.content, text="选择要前往的区域（未解锁的区域无法前往）",
                 font=FONT_S, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18)
        wrap = tk.Frame(self.content, bg=BG)
        wrap.pack(fill="both", expand=True, padx=14, pady=12)
        lock_map = {
            "cave": "cave_unlock", "ruin": "ruin_unlock", "snow": "snow_unlock",
            "harbor": "harbor_unlock", "graveyard": "graveyard_unlock",
            "dragon_unlock": "dragon_unlock",
        }
        for sid, s in scene_data.items():
            unlocked = self.p.get(lock_map.get(sid, ""), True) if sid in lock_map else True
            card = tk.Frame(wrap, bg=PANEL)
            card.pack(fill="x", pady=3)
            mark = "●" if sid == self.p["location"] else "○"
            tk.Label(card, text=f"{mark} {s['name']}", font=FONT_B, bg=PANEL,
                     fg=(GOLD if sid == self.p["location"] else FG),
                     width=12, anchor="w").pack(side="left", padx=12, pady=8)
            tk.Label(card, text=s["desc"], font=FONT_S, bg=PANEL, fg=FG_DIM,
                     anchor="w").pack(side="left", fill="x", expand=True)
            if unlocked:
                state = "（当前所在）" if sid == self.p["location"] else "前往"
                b = make_button(card, state, lambda x=sid: self.do_move(x), width=8)
                if sid == self.p["location"]:
                    b.configure(state="disabled", bg=PANEL3, fg=FG_DIM)
                b.pack(side="right", padx=12, pady=6)
            else:
                tk.Label(card, text="未解锁", font=FONT_S, bg=PANEL, fg=DANGER).pack(side="right", padx=12)
    def do_move(self, sid):
        self.p["location"] = sid
        self.log(f"你来到了【{scene_data[sid]['name']}】")
        self.show_page("explore")
    # ==================================================================
    #                          页 面：背包
    # ==================================================================
    def page_inventory(self):
        tk.Label(self.content, text="背包", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16, 2))
        tk.Label(self.content, text=f"共 {len(self.p['inventory'])} 件物品",
                 font=FONT_S, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18)
        wrap = tk.Frame(self.content, bg=BG)
        wrap.pack(fill="both", expand=True, padx=14, pady=10)
        cols = ("名称", "类型", "说明")
        self.inv_tree = make_tree(wrap, cols, (170, 80, 380), height=13)
        self.inv_tree.pack(side="left", fill="both", expand=True)
        sb = ttk.Scrollbar(wrap, command=self.inv_tree.yview)
        sb.pack(side="left", fill="y")
        self.inv_tree.configure(yscrollcommand=sb.set)
        type_cn = {"consume": "消耗品", "weapon": "武器", "armor": "防具",
                   "gift": "礼物", "material": "材料", "quest": "任务道具"}
        for idx, it in enumerate(self.p["inventory"]):
            self.inv_tree.insert("", "end", iid=str(idx),
                                 values=(it["name"], type_cn.get(it.get("type"), "其他"),
                                         it.get("desc", "")))
        if self.p["inventory"]:
            self.inv_tree.selection_set("0")
        # 操作区
        side = tk.Frame(self.content, bg=BG)
        side.pack(fill="x", padx=14, pady=(0, 12))
        make_button(side, "使用 / 装备", self.inv_use, accent=True, width=12).pack(side="left")
        make_button(side, "丢弃", self.inv_drop, danger=True, width=8).pack(side="left", padx=8)
        make_button(side, "刷新", lambda: self.show_page("inventory"), width=8).pack(side="left")
    def _inv_selected(self):
        sel = self.inv_tree.selection()
        if not sel:
            messagebox.showinfo("提示", "请先选择一件物品。", parent=self)
            return None
        return int(sel[0])
    def inv_use(self):
        idx = self._inv_selected()
        if idx is None:
            return
        it = self.p["inventory"][idx]
        t = it.get("type")
        if t == "consume":
            atk, df, mx = calc_total_stats()
            msg = []
            if "hp" in it:
                val = it["hp"] + self.p["affection"].get("lina", 0) // 10
                self.p["hp"] = min(mx, self.p["hp"] + val)
                msg.append(f"恢复 {val} HP")
            if "mp" in it:
                self.p["mp"] = min(self.p["max_mp"], self.p["mp"] + it["mp"])
                msg.append(f"恢复 {it['mp']} MP")
            self.p["inventory"].pop(idx)
            self.log(f"使用【{it['name']}】，" + "，".join(msg) if msg else f"使用了{it['name']}")
        elif t in ("weapon", "armor"):
            slot = "weapon" if t == "weapon" else "armor"
            old = self.p["equip"][slot]
            self.p["equip"][slot] = it
            self.p["inventory"].pop(idx)
            if old:
                self.p["inventory"].append(old)
                self.log(f"装备【{it['name']}】，换下【{old['name']}】")
            else:
                self.log(f"装备【{it['name']}】")
        elif t == "gift":
            self.log("这是礼物，请在「女主养成」中赠送给她。")
        else:
            self.log(f"【{it['name']}】无法直接使用。")
        self.refresh_header()
        self.show_page("inventory")
    def inv_drop(self):
        idx = self._inv_selected()
        if idx is None:
            return
        it = self.p["inventory"][idx]
        if it.get("type") == "quest":
            self.log(f"【{it['name']}】是任务道具，不能丢弃！")
            return
        if not messagebox.askyesno("丢弃", f"确定要丢弃【{it['name']}】吗？", parent=self):
            return
        self.p["inventory"].pop(idx)
        self.log(f"丢弃了【{it['name']}】")
        self.refresh_header()
        self.show_page("inventory")
    # ==================================================================
    #                          页 面：道具商店
    # ==================================================================
    def page_shop(self):
        tk.Label(self.content, text="道具商店", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16, 2))
        tk.Label(self.content, text="选中物品后点击购买；礼物可用于女主养成",
                 font=FONT_S, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18)
        wrap = tk.Frame(self.content, bg=BG)
        wrap.pack(fill="both", expand=True, padx=14, pady=10)
        self.shop_tree = make_tree(wrap, ("名称", "效果", "价格"), (190, 300, 90), height=13)
        self.shop_tree.pack(side="left", fill="both", expand=True)
        sb = ttk.Scrollbar(wrap, command=self.shop_tree.yview)
        sb.pack(side="left", fill="y")
        self.shop_tree.configure(yscrollcommand=sb.set)
        order = ["consume", "weapon", "armor", "gift", "material"]
        keys = sorted(shop_item_data.keys(),
                      key=lambda k: (order.index(shop_item_data[k].get("type", "material"))
                                     if shop_item_data[k].get("type") in order else 99))
        self.shop_keys = keys
        for k in keys:
            it = shop_item_data[k]
            self.shop_tree.insert("", "end", iid=k,
                                  values=(it["name"], it.get("desc", ""), f"{it['price']} G"))
        side = tk.Frame(self.content, bg=BG)
        side.pack(fill="x", padx=14, pady=(0, 12))
        make_button(side, "购买", self.shop_buy, accent=True, width=10).pack(side="left")
        tk.Label(side, text=f"当前金币：{self.p['gold']} G", font=FONT_B,
                 bg=BG, fg=GOLD).pack(side="left", padx=14)
    def shop_buy(self):
        sel = self.shop_tree.selection()
        if not sel:
            messagebox.showinfo("提示", "请先选择要购买的物品。", parent=self)
            return
        k = sel[0]
        it = shop_item_data[k]
        if self.p["gold"] < it["price"]:
            self.log(f"金币不足，无法购买【{it['name']}】。")
            return
        self.p["gold"] -= it["price"]
        self.p["inventory"].append(it.copy())
        self.log(f"购买了【{it['name']}】，花费 {it['price']} 金币。")
        self.refresh_header()
        self.show_page("shop")
    # ==================================================================
    #                          页 面：服装店
    # ==================================================================
    def page_clothes(self):
        tk.Label(self.content, text="服装店", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16, 2))
        tk.Label(self.content, text="购买后可为主角或女主换装（女主换装提升好感）",
                 font=FONT_S, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18)
        wrap = tk.Frame(self.content, bg=BG)
        wrap.pack(fill="both", expand=True, padx=14, pady=10)
        self.cloth_tree = make_tree(wrap, ("名称", "属性加成", "价格", "状态"), (170, 150, 90, 100), height=11)
        self.cloth_tree.pack(side="left", fill="both", expand=True)
        sb = ttk.Scrollbar(wrap, command=self.cloth_tree.yview)
        sb.pack(side="left", fill="y")
        self.cloth_tree.configure(yscrollcommand=sb.set)
        for cid, c in clothes_data.items():
            b = c.get("bonus", {})
            bstr = "  ".join(f"{k}+{v}" for k, v in b.items()) if b else "无加成"
            owned = "已拥有" if cid in self.p["owned_clothes"] else "未购买"
            self.cloth_tree.insert("", "end", iid=cid,
                                   values=(c["name"], bstr, f"{c['price']} G", owned))
        if clothes_data:
            first = next(iter(clothes_data))
            self.cloth_tree.selection_set(first)
        side = tk.Frame(self.content, bg=BG)
        side.pack(fill="x", padx=14, pady=(0, 12))
        make_button(side, "购买", self.cloth_buy, accent=True, width=10).pack(side="left")
        make_button(side, "主角穿上", self.cloth_wear_player, width=10).pack(side="left", padx=8)
        tk.Label(side, text=f"当前金币：{self.p['gold']} G", font=FONT_B,
                 bg=BG, fg=GOLD).pack(side="left", padx=14)
    def cloth_buy(self):
        sel = self.cloth_tree.selection()
        if not sel:
            messagebox.showinfo("提示", "请先选择一件服装。", parent=self)
            return
        cid = sel[0]
        c = clothes_data[cid]
        if cid in self.p["owned_clothes"]:
            self.log(f"你已经拥有【{c['name']}】，无需重复购买。")
            return
        if self.p["gold"] < c["price"]:
            self.log(f"金币不足，无法购买【{c['name']}】。")
            return
        self.p["gold"] -= c["price"]
        self.p["owned_clothes"].append(cid)
        self.log(f"购买了服装【{c['name']}】。")
        self.refresh_header()
        self.show_page("clothes")
    def cloth_wear_player(self):
        sel = self.cloth_tree.selection()
        if not sel:
            return
        cid = sel[0]
        if cid not in self.p["owned_clothes"]:
            self.log("你还没有这件服装，先购买吧。")
            return
        self.p["wearing"]["player"] = cid
        self.log(f"你穿上了【{clothes_data[cid]['name']}】。")
        self.refresh_header()
        self.show_page("clothes")
    # ==================================================================
    #                          页 面：女主养成
    # ==================================================================
    def page_heroine(self):
        tk.Label(self.content, text="女主养成", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16, 2))
        tk.Label(self.content, text="对话 / 赠礼 / 约会 / 换装提升好感，满 100 可告白；好感解锁专属羁绊加成",
                 font=FONT_S, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18)
        row = tk.Frame(self.content, bg=BG)
        row.pack(fill="both", expand=True, padx=14, pady=10)
        for hid, h in heroine_def.items():
            aff = self.p["affection"].get(hid, 0)
            stage = stage_text(hid, aff)
            card = tk.Frame(row, bg=PANEL, bd=0)
            card.pack(side="left", fill="both", expand=True, padx=5)
            tk.Label(card, text=h["name"], font=("Microsoft YaHei UI", 13, "bold"),
                     bg=PANEL, fg=GOLD).pack(anchor="w", padx=12, pady=(10, 0))
            tk.Label(card, text=f"{h['race']} · {h['role']}", font=FONT_S,
                     bg=PANEL, fg=FG_DIM).pack(anchor="w", padx=12)
            bar = StatBar(card, 210, 16, "#e0568a")
            bar.pack(padx=12, pady=6, anchor="w")
            bar.set(aff / 100.0, f"好感 {aff} / 100")
            tk.Label(card, text=f"关系：{stage}", font=FONT_S, bg=PANEL, fg=FG).pack(anchor="w", padx=12)
            worn = self.p["wearing"].get(hid)
            worn_name = clothes_data[worn]["name"] if worn else "无"
            tk.Label(card, text=f"服装：{worn_name}", font=FONT_S,
                     bg=PANEL, fg=FG_DIM).pack(anchor="w", padx=12, pady=(2, 0))
            tk.Label(card, text=f"羁绊：{h['buff_desc']}", font=FONT_S, bg=PANEL, fg=OK_COLOR,
                     wraplength=px(220), justify="left").pack(anchor="w", padx=12, pady=(4, 8))
            btns = tk.Frame(card, bg=PANEL)
            btns.pack(fill="x", padx=10, pady=(0, 12))
            make_button(btns, "对话", lambda x=hid: self.heroine_talk(x), width=6, font=FONT_S).pack(side="left", padx=2, pady=2)
            make_button(btns, "送礼", lambda x=hid: self.heroine_gift(x), width=6, font=FONT_S).pack(side="left", padx=2, pady=2)
            make_button(btns, "约会", lambda x=hid: self.heroine_date(x), width=6, font=FONT_S).pack(side="left", padx=2, pady=2)
            btns2 = tk.Frame(card, bg=PANEL)
            btns2.pack(fill="x", padx=10, pady=(0, 12))
            make_button(btns2, "换装", lambda x=hid: self.heroine_dress(x), width=6, font=FONT_S).pack(side="left", padx=2)
            make_button(btns2, "告白", lambda x=hid: self.heroine_confess(x), accent=True,
                        width=6, font=FONT_S).pack(side="left", padx=2)
    def heroine_talk(self, hid):
        h = heroine_def[hid]
        aff = self.p["affection"].get(hid, 0)
        pool = h["dialog_low"] if aff < 30 else (h["dialog_mid"] if aff < 60 else h["dialog_high"])
        self.log(f"{h['name']}：{random.choice(pool)}")
        self.p["affection"][hid] = aff + 3
        self.log(f"{h['name']}好感度 +3，当前 {self.p['affection'][hid]}。")
        self.show_page("heroine")
    def heroine_gift(self, hid):
        h = heroine_def[hid]
        gifts = [(i, it) for i, it in enumerate(self.p["inventory"]) if it.get("type") == "gift"]
        if not gifts:
            self.log("背包里没有礼物，可到道具商店购买鲜花、甜点等。")
            messagebox.showinfo("赠礼", "背包里没有礼物。\n可到「道具商店」购买鲜花、甜点等礼物。", parent=self)
            return
        opts = []
        for i, it in gifts:
            fav = "  (最喜欢)" if it.get("key") == h["fav_gift"] else ""
            opts.append((f"{it['name']}  好感+{it.get('affection', 0)}{fav}", i))
        idx = self.ask_choice(f"赠送礼物给 {h['name']}", opts)
        if idx is None:
            return
        it = self.p["inventory"][idx]
        val = it.get("affection", 0)
        if it.get("key") == h["fav_gift"]:
            val = int(val * 1.5)
            self.log(f"这是{h['name']}最喜欢的礼物，她露出了惊喜的笑容！")
        self.p["inventory"].pop(idx)
        self.p["affection"][hid] += val
        self.log(f"送出【{it['name']}】，{h['name']}好感度 +{val}，当前 {self.p['affection'][hid]}。")
        self.refresh_header()
        self.show_page("heroine")
    def heroine_date(self, hid):
        h = heroine_def[hid]
        opts = [("森林散步   免费           好感 +5", (0, 5)),
                ("湖畔赏景   50 金币        好感 +10", (50, 10)),
                ("豪华晚餐   150 金币       好感 +18", (150, 18)),
                ("星空赏月   200 金币       好感 +25", (200, 25))]
        pick = self.ask_choice(f"与 {h['name']} 约会", opts, "选择约会地点")
        if pick is None:
            return
        cost, val = pick
        if self.p["gold"] < cost:
            self.log("金币不足，无法进行这次约会。")
            return
        self.p["gold"] -= cost
        self.p["affection"][hid] += val
        self.log(f"你们一起度过了愉快的时光。{random.choice(h['date_events'])}")
        self.log(f"{h['name']}好感度 +{val}，当前 {self.p['affection'][hid]}。")
        self.refresh_header()
        self.show_page("heroine")
    def heroine_dress(self, hid):
        h = heroine_def[hid]
        if not self.p["owned_clothes"]:
            self.log("你还没有任何服装，去服装店购买吧。")
            messagebox.showinfo("换装", "还没有任何服装，请先到「服装店」购买。", parent=self)
            return
        opts = [(clothes_data[cid]["name"], cid) for cid in self.p["owned_clothes"]]
        opts.append(("（脱下当前服装）", None))
        cid = self.ask_choice(f"为 {h['name']} 换装", opts)
        if cid is None and not opts:
            return
        if cid is None:
            self.p["wearing"][hid] = None
            self.log(f"{h['name']}脱下了服装。")
        else:
            self.p["wearing"][hid] = cid
            self.p["affection"][hid] += 2
            self.log(f"{h['name']}穿上了【{clothes_data[cid]['name']}】，好感度 +2！")
        self.show_page("heroine")
    def heroine_confess(self, hid):
        h = heroine_def[hid]
        if self.p.get("heroine_confess", {}).get(hid):
            self.log(f"你和{h['name']}已经是恋人了。")
            return
        aff = self.p["affection"].get(hid, 0)
        if aff < 100:
            self.log(f"{h['name']}好感度不足（需要 100，当前 {aff}），暂时无法告白。")
            messagebox.showinfo("告白", f"好感度不足。\n需要 100，当前 {aff}。", parent=self)
            return
        if not messagebox.askyesno("告白", f"确定要向{h['name']}告白吗？", parent=self):
            return
        self.p["heroine_confess"][hid] = True
        self.log(f"你鼓起勇气向{h['name']}告白……")
        self.log(f"{h['name']}：{h['confess_line']}")
        self.log(f"她接受了你的告白，你们成为了恋人！")
        messagebox.showinfo("告白成功", f"{h['name']}接受了你的告白！", parent=self)
        self.show_page("heroine")
    # ==================================================================
    #                          页 面：伙伴管理
    # ==================================================================
    def page_companion(self):
        tk.Label(self.content, text="伙伴管理", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16, 2))
        tk.Label(self.content, text="接取招募任务，完成后伙伴自动入队；可为伙伴装备武器与防具",
                 font=FONT_S, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18)
        wrap = tk.Frame(self.content, bg=BG)
        wrap.pack(fill="both", expand=True, padx=14, pady=10)
        self.comp_tree = make_tree(wrap, ("名字", "种族/职业", "等级", "状态", "HP", "好感"),
                                   (90, 150, 60, 110, 110, 60), height=13)
        self.comp_tree.pack(side="left", fill="both", expand=True)
        sb = ttk.Scrollbar(wrap, command=self.comp_tree.yview)
        sb.pack(side="left", fill="y")
        self.comp_tree.configure(yscrollcommand=sb.set)
        for cid, c in self.p["companions"].items():
            in_team = cid in self.p["team"]
            if in_team:
                state = "随行中"
            elif c.get("recruited"):
                state = "已招募(待命)"
            else:
                state = "未招募"
            cmax, _, _ = calc_companion_stats(cid)
            self.comp_tree.insert("", "end", iid=cid,
                                  values=(c["name"], f"{c['race']}·{c['role']}",
                                          f"Lv.{c.get('level', 1)}", state,
                                          f"{c['current_hp']}/{cmax}", c["affection"]))
        first = next(iter(self.p["companions"]))
        self.comp_tree.selection_set(first)
        side = tk.Frame(self.content, bg=BG)
        side.pack(fill="x", padx=14, pady=(0, 12))
        make_button(side, "接招募任务", self.comp_recruit, width=11).pack(side="left")
        make_button(side, "入队", self.comp_join, accent=True, width=7).pack(side="left", padx=6)
        make_button(side, "离队", self.comp_leave, width=7).pack(side="left")
        make_button(side, "装备武器", lambda: self.comp_equip("weapon"), width=9).pack(side="left", padx=6)
        make_button(side, "装备防具", lambda: self.comp_equip("armor"), width=9).pack(side="left")
        make_button(side, "卸下装备", self.comp_unequip, width=9).pack(side="left", padx=6)
    def _comp_selected(self):
        sel = self.comp_tree.selection()
        if not sel:
            messagebox.showinfo("提示", "请先选择一位伙伴。", parent=self)
            return None
        return sel[0]
    def comp_recruit(self):
        cid = self._comp_selected()
        if cid is None:
            return
        c = self.p["companions"][cid]
        if c.get("recruited"):
            self.log(f"{c['name']}已经加入队伍了。")
            return
        qid = c["recruit_quest"]
        for q in self.p["quest_list"]:
            if q["id"] == qid:
                self.log(f"你已经接取了招募{ c['name'] }的任务，去完成它吧。")
                return
        self.p["quest_list"].append({
            "id": qid,
            "desc": f"招募{c['name']}，完成【{qid}】",
            "progress": 0, "target": 1, "complete": False,
        })
        self.log(f"接取招募支线：{qid}。可在「任务日志」查看进度。")
        self.show_page("companion")
    def comp_join(self):
        cid = self._comp_selected()
        if cid is None:
            return
        c = self.p["companions"][cid]
        if not c.get("recruited"):
            self.log(f"{c['name']}尚未加入，先接取并完成招募任务。")
            return
        if cid in self.p["team"]:
            self.log(f"{c['name']}已经在队伍中了。")
            return
        self.p["team"].append(cid)
        self.log(f"{c['name']}加入了队伍！")
        self.show_page("companion")
    def comp_leave(self):
        cid = self._comp_selected()
        if cid is None:
            return
        c = self.p["companions"][cid]
        if cid in self.p["team"]:
            self.p["team"].remove(cid)
            self.log(f"{c['name']}回到营地待命。")
        else:
            self.log(f"{c['name']}不在队伍中。")
        self.show_page("companion")
    def comp_equip(self, slot):
        cid = self._comp_selected()
        if cid is None:
            return
        c = self.p["companions"][cid]
        label = "武器" if slot == "weapon" else "防具"
        cands = [(i, it) for i, it in enumerate(self.p["inventory"]) if it.get("type") == slot]
        if not cands:
            self.log(f"背包中没有可装备的{label}。")
            messagebox.showinfo("装备", f"背包中没有可装备的{label}。", parent=self)
            return
        opts = [(f"{it['name']}   {it.get('desc', '')}", i) for i, it in cands]
        idx = self.ask_choice(f"为 {c['name']} 装备{label}", opts)
        if idx is None:
            return
        gear = self.p["inventory"][idx]
        old = c["equip"][slot]
        c["equip"][slot] = gear
        self.p["inventory"].pop(idx)
        if old:
            self.p["inventory"].append(old)
        self.log(f"{c['name']}装备了【{gear['name']}】。")
        self.refresh_header()
        self.show_page("companion")
    def comp_unequip(self):
        cid = self._comp_selected()
        if cid is None:
            return
        c = self.p["companions"][cid]
        removed = []
        for slot in ("weapon", "armor"):
            if c["equip"][slot]:
                removed.append(c["equip"][slot]["name"])
                self.p["inventory"].append(c["equip"][slot])
                c["equip"][slot] = None
        if removed:
            self.log(f"从{c['name']}身上卸下了：" + "、".join(removed))
        else:
            self.log(f"{c['name']}没有装备任何物品。")
        self.show_page("companion")
    # ==================================================================
    #                          页 面：NPC 互动
    # ==================================================================
    def page_npc(self):
        sid = self.p["location"]
        tk.Label(self.content, text=f"NPC 互动 · {scene_data[sid]['name']}",
                 font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16, 2))
        avail = [nid for nid, n in npc_data.items() if n.get("scene") == sid]
        if not avail:
            tk.Label(self.content, text="这里没有可以互动的 NPC。",
                     font=FONT, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18, pady=20)
            make_button(self.content, "切换场景", lambda: self.show_page("move"),
                        width=12).pack(anchor="w", padx=18)
            return
        tk.Label(self.content, text="选择要交谈的对象", font=FONT_S,
                 bg=BG, fg=FG_DIM).pack(anchor="w", padx=18)
        wrap = tk.Frame(self.content, bg=BG)
        wrap.pack(fill="both", expand=True, padx=14, pady=10)
        self.npc_tree = make_tree(wrap, ("名字", "好感度", "特殊交互"), (150, 100, 220), height=13)
        self.npc_tree.pack(side="left", fill="both", expand=True)
        sb = ttk.Scrollbar(wrap, command=self.npc_tree.yview)
        sb.pack(side="left", fill="y")
        self.npc_tree.configure(yscrollcommand=sb.set)
        action_cn = {
            "shop": "打开商店", "unlock_ruin": "解锁古老遗迹",
            "unlock_snow": "解锁雪原", "unlock_harbor": "解锁港湾",
            "unlock_graveyard": "解锁墓园", "unlock_dragon": "解锁龙域",
            "bless_heal": "治疗(一次性)", "bless_mp": "恢复魔力(一次性)",
            "bless_def": "防御永久+2(一次性)", "bless_all": "龙之祝福(一次性)",
            "heal_team": "全队治疗(一次性)",
        }
        for nid in avail:
            n = npc_data[nid]
            aff = self.p.get("npc_affection", {}).get(nid, 0)
            act = action_cn.get(n.get("action"), "—")
            if n.get("gift_item") and not self.p.get("npc_gift_got", {}).get(nid):
                act = "有赠礼"
            self.npc_tree.insert("", "end", iid=nid, values=(n["name"], aff, act))
        self.npc_tree.selection_set(avail[0])
        side = tk.Frame(self.content, bg=BG)
        side.pack(fill="x", padx=14, pady=(0, 12))
        make_button(side, "与他/她交谈", self.npc_talk, accent=True, width=13).pack(side="left")
    def npc_talk(self):
        sel = self.npc_tree.selection()
        if not sel:
            messagebox.showinfo("提示", "请先选择一位 NPC。", parent=self)
            return
        npc_id = sel[0]
        npc = npc_data[npc_id]
        p = self.p
        # 动态台词
        if npc_id == "elder" and p["moonflower_done"]:
            dialog = npc.get("dialog_after_moonflower", npc["dialog"])
        elif npc_id == "hunter" and p["ruin_unlock"]:
            dialog = npc.get("dialog_after_ruin", npc["dialog"])
        elif npc_id == "merchant" and p["gold"] > 1000:
            dialog = npc.get("dialog_rich", npc["dialog"])
        else:
            dialog = npc["dialog"]
        self.log(f"—— 与【{npc['name']}】交谈 ——")
        for line in dialog:
            self.log(f"{npc['name']}：{line}")
        # NPC 好感
        p.setdefault("npc_affection", {})
        p["npc_affection"][npc_id] = p["npc_affection"].get(npc_id, 0) + 2
        self.log(f"{npc['name']}对你的好感度 +2（当前 {p['npc_affection'][npc_id]}）。")
        # 一次性赠礼 / 金币
        if npc.get("once"):
            p.setdefault("npc_gift_got", {})
            if npc.get("gift_item"):
                gk = npc["gift_item"]
                if gk in shop_item_data and not p["npc_gift_got"].get(npc_id):
                    p["inventory"].append(shop_item_data[gk].copy())
                    p["npc_gift_got"][npc_id] = True
                    self.log(f"{npc['name']}赠送了你【{shop_item_data[gk]['name']}】！")
            if npc.get("reward_gold") and not p["npc_gift_got"].get(npc_id + "_gold"):
                p["gold"] += npc["reward_gold"]
                p["npc_gift_got"][npc_id + "_gold"] = True
                self.log(f"获得 {npc['reward_gold']} 金币！")
        # 特殊交互
        act = npc.get("action")
        if act == "shop":
            self.show_page("shop")
            return
        if act in ("unlock_ruin", "unlock_snow", "unlock_harbor", "unlock_graveyard", "unlock_dragon"):
            flag = {"unlock_ruin": "ruin_unlock", "unlock_snow": "snow_unlock",
                    "unlock_harbor": "harbor_unlock", "unlock_graveyard": "graveyard_unlock",
                    "unlock_dragon": "dragon_unlock"}[act]
            if not p.get(flag):
                p[flag] = True
                nm = {"unlock_ruin": "古老遗迹", "unlock_snow": "雪原", "unlock_harbor": "港湾",
                      "unlock_graveyard": "墓园", "unlock_dragon": "龙域"}[act]
                self.log(f"{npc['name']}告诉了你方位，【{nm}】已解锁！")
        elif act in ("bless_heal", "bless_mp", "bless_def", "bless_all", "heal_team"):
            p.setdefault("npc_once", {})
            if p["npc_once"].get(npc_id):
                self.log(f"{npc['name']}的帮助已经生效过了。")
            else:
                p["npc_once"][npc_id] = True
                atk, df, mx = calc_total_stats()
                if act == "bless_heal":
                    p["hp"] = mx
                    self.log("树之精灵赐予你自然祝福，生命完全恢复！")
                elif act == "bless_mp":
                    p["mp"] = p["max_mp"]
                    self.log("幽灵学者为你恢复了全部魔力！")
                elif act == "bless_def":
                    p["base_defense"] += 2
                    self.log("雪女祝福了你，防御力永久 +2！")
                elif act == "bless_all":
                    p["hp"] = mx
                    p["mp"] = p["max_mp"]
                    p["base_attack"] += 3
                    self.log("龙族长老赐予你龙之祝福：HP/MP 回满，攻击力永久 +3！")
                elif act == "heal_team":
                    p["hp"] = mx
                    p["mp"] = p["max_mp"]
                    for cid in p["companions"]:
                        comp = p["companions"][cid]
                        chp, _, _ = calc_companion_stats(cid)
                        comp["current_hp"] = chp
                        comp["current_mp"] = comp["base_mp"]
                    self.log("亡灵牧师施展圣光，全队 HP/MP 恢复！")
        # 村长月光花支线
        if npc_id == "elder" and not p["quest_moonflower"] and not p["moonflower_done"]:
            if messagebox.askyesno("支线任务", "接受月光花支线任务吗？\n（前往森林收集 3 朵月光花净化泉水）",
                                   parent=self):
                p["quest_moonflower"] = True
                self.log("接取支线任务【月光花净化泉水】！前往森林寻找月光花。")
        check_quest_complete()
        self.refresh_header()
        self.show_page("npc")
    # ==================================================================
    #                          页 面：任务日志
    # ==================================================================
    def page_quest(self):
        tk.Label(self.content, text="任务日志", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16, 6))
        box = tk.Text(self.content, bg=PANEL, fg=FG, font=FONT, relief="flat",
                      wrap="word", padx=16, pady=12, height=20)
        box.pack(fill="both", expand=True, padx=14, pady=(0, 14))
        p = self.p
        lines = []
        lines.append("【主线任务】击败魔王，终结黑暗！")
        lines.append("    状态：" + ("已完成" if p["game_over"] else "进行中"))
        lines.append("")
        lines.append("【支线任务】")
        if p["quest_moonflower"]:
            lines.append(f"    月光花净化泉水：收集月光花 {p['moonflower_count']}/3")
        elif p["moonflower_done"]:
            lines.append("    月光花净化泉水：已完成")
        else:
            lines.append("    月光花净化泉水：未接取")
        lines.append("")
        lines.append("【女主养成进度】")
        for hid, h in heroine_def.items():
            aff = p["affection"].get(hid, 0)
            lines.append(f"    {h['name']}：好感 {aff} / 100    关系：{stage_text(hid, aff)}")
        lines.append("")
        lines.append("【伙伴招募任务】")
        pending = [(cid, c) for cid, c in p["companions"].items() if not c.get("recruited")]
        if pending:
            for cid, c in pending:
                lines.append(f"    {c['name']}：招募任务【{c['recruit_quest']}】待完成")
        else:
            lines.append("    全部伙伴均已加入队伍。")
        lines.append("")
        lines.append("【其他任务】")
        if not p["quest_list"]:
            lines.append("    暂无额外任务")
        else:
            for q in p["quest_list"]:
                st = "已完成" if q["complete"] else "进行中"
                lines.append(f"    {q['desc']}    进度 {q['progress']}/{q['target']}    {st}")
        box.insert("1.0", "\n".join(lines))
        box.configure(state="disabled")
    # ==================================================================
    #                          页 面：营地 / 状态 / 存档
    # ==================================================================
    def page_camp(self):
        tk.Label(self.content, text="营地休息", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16, 4))
        tk.Label(self.content, text="在营地休整，恢复主角与所有伙伴的 HP，主角恢复 MP。",
                 font=FONT, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18, pady=(0, 14))
        make_button(self.content, "开始休息", self.do_camp, accent=True, width=14,
                    font=("Microsoft YaHei UI", 11, "bold")).pack(anchor="w", padx=18)
    def do_camp(self):
        p = self.p
        atk, df, mx = calc_total_stats()
        p["hp"] = mx
        p["mp"] = p["max_mp"]
        for cid in p["companions"]:
            comp = p["companions"][cid]
            chp, _, _ = calc_companion_stats(cid)
            comp["current_hp"] = chp
            comp["current_mp"] = comp["base_mp"]
        self.log("全队 HP 完全恢复，所有人 MP 回满！")
        self.refresh_header()
        self.show_page("camp")
    def page_status(self):
        tk.Label(self.content, text="角色状态", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16, 6))
        box = tk.Text(self.content, bg=PANEL, fg=FG, font=FONT, relief="flat",
                      wrap="word", padx=16, pady=12, height=20)
        box.pack(fill="both", expand=True, padx=14, pady=(0, 14))
        p = self.p
        atk, df, mx = calc_total_stats()
        lines = [f"【主角】{p['name']}    Lv.{p.get('level', 1)}",
                 f"    经验：{p.get('exp', 0)} / {p.get('next_exp', 100)}",
                 f"    HP：{p['hp']} / {mx}      MP：{p['mp']} / {p['max_mp']}",
                 f"    攻击：{atk}      防御：{df}",
                 f"    金币：{p['gold']}",
                 (f"    武器：{p['equip']['weapon']['name'] if p['equip']['weapon'] else '无'}"
                  f"    防具：{p['equip']['armor']['name'] if p['equip']['armor'] else '无'}"
                  f"    服装：{clothes_data[p['wearing']['player']]['name'] if p['wearing'].get('player') else '无'}"),
                 "",
                 "【女主羁绊】"]
        for hid, h in heroine_def.items():
            aff = p["affection"].get(hid, 0)
            worn = p["wearing"].get(hid)
            lines.append(f"    {h['name']}（{h['role']}）好感 {aff}    关系：{stage_text(hid, aff)}")
            lines.append(f"        羁绊：{h['buff_desc']}    服装：{clothes_data[worn]['name'] if worn else '无'}")
        lines.append("")
        lines.append("【伙伴队伍】")
        if not p["team"]:
            lines.append("    暂无伙伴同行。")
        for cid in p["team"]:
            c = p["companions"][cid]
            cmax, catk, cdef = calc_companion_stats(cid)
            lines.append(f"    {c['name']}  Lv.{c.get('level', 1)}    HP {c['current_hp']}/{cmax}    "
                         f"MP {c['current_mp']}/{c['base_mp']}")
            lines.append(f"        攻击 {catk}    防御 {cdef}    好感 {c['affection']}    "
                         f"武器 {c['equip']['weapon']['name'] if c['equip']['weapon'] else '无'}    "
                         f"防具 {c['equip']['armor']['name'] if c['equip']['armor'] else '无'}")
        lines.append("")
        lines.append("【主角技能】")
        for sid in p["skills"]:
            sk = skill_data[sid]
            lines.append(f"    {sk['name']}    MP {sk['mp_cost']}    {sk['desc']}")
        box.insert("1.0", "\n".join(lines))
        box.configure(state="disabled")
    def page_save(self):
        tk.Label(self.content, text="存档 / 读档", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16, 4))
        tk.Label(self.content, text="存档会写入游戏目录下的 save.json",
                 font=FONT, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18, pady=(0, 14))
        row = tk.Frame(self.content, bg=BG)
        row.pack(anchor="w", padx=18)
        make_button(row, "保存游戏", self.do_save, accent=True, width=12).pack(side="left")
        make_button(row, "读取存档", self.do_load, width=12).pack(side="left", padx=8)
        make_button(row, "重新开始", self.do_restart, danger=True, width=12).pack(side="left")
    def do_restart(self):
        if not messagebox.askyesno("重新开始", "确定要放弃当前进度，重新开始游戏吗？", parent=self):
            return
        name = simpledialog.askstring("新的冒险", "请输入冒险者名字：",
                                      initialvalue=self.p["name"] or "冒险者", parent=self)
        if not name:
            return
        self._new_game(name)
        self.show_page("explore")
        self.log(f"新的冒险开始了！冒险者：{name}")
    # ==================================================================
    #                          战 斗 系 统
    # ==================================================================
    def start_battle(self, monster_id):
        m = monsters[monster_id]
        self.bt = {
            "mid": monster_id, "name": m["name"], "hp": m["hp"], "maxhp": m["hp"],
            "attack": m["attack"], "participated": [], "defending": False, "over": False,
        }
        self.log(f"遭遇怪物：{m['name']}！进入战斗！")
        self.show_page("battle")
    def page_battle(self):
        bt = self.bt
        if not bt:
            self.show_page("explore")
            return
        # 敌人
        foe = tk.Frame(self.content, bg=PANEL)
        foe.pack(fill="x", padx=14, pady=(14, 6))
        tk.Label(foe, text=bt["name"], font=("Microsoft YaHei UI", 16, "bold"),
                 bg=PANEL, fg=DANGER).pack(anchor="w", padx=16, pady=(10, 0))
        fbar = StatBar(foe, 520, 20, DANGER)
        fbar.pack(anchor="w", padx=16, pady=(4, 12))
        fbar.set(bt["hp"] / max(1, bt["maxhp"]), f"{max(0, bt['hp'])} / {bt['maxhp']}")
        tk.Label(foe, text=f"攻击力 {bt['attack']}", font=FONT_S,
                 bg=PANEL, fg=FG_DIM).pack(anchor="w", padx=16, pady=(0, 10))
        # 我方
        mine = tk.Frame(self.content, bg=PANEL)
        mine.pack(fill="x", padx=14, pady=6)
        atk, df, mx = calc_total_stats()
        tk.Label(mine, text=f"{self.p['name']}  Lv.{self.p.get('level', 1)}", font=FONT_B,
                 bg=PANEL, fg=GOLD).pack(anchor="w", padx=16, pady=(10, 0))
        pb = StatBar(mine, 520, 16, HP_COLOR)
        pb.pack(anchor="w", padx=16, pady=3)
        pb.set(self.p["hp"] / max(1, mx), f"HP  {self.p['hp']} / {mx}")
        mb = StatBar(mine, 520, 16, MP_COLOR)
        mb.pack(anchor="w", padx=16, pady=(0, 8))
        mb.set(self.p["mp"] / max(1, self.p["max_mp"]), f"MP  {self.p['mp']} / {self.p['max_mp']}")
        for cid in self.p["team"]:
            c = self.p["companions"][cid]
            cmax, catk, cdef = calc_companion_stats(cid)
            row = tk.Frame(mine, bg=PANEL)
            row.pack(fill="x", padx=16, pady=2)
            dead = "（倒地）" if c["current_hp"] <= 0 else ""
            tk.Label(row, text=f"◆ {c['name']}{dead}", font=FONT_S, bg=PANEL, fg=FG,
                     width=12, anchor="w").pack(side="left")
            cb = StatBar(row, 300, 12, HP_COLOR)
            cb.pack(side="left")
            cb.set(c["current_hp"] / max(1, cmax), f"{max(0, c['current_hp'])}/{cmax}")
            tk.Label(row, text=f"  MP {c['current_mp']}/{c['base_mp']}", font=FONT_S,
                     bg=PANEL, fg=FG_DIM).pack(side="left")
        tk.Frame(mine, bg=PANEL, height=10).pack()
        # 操作按钮
        acts = tk.Frame(self.content, bg=BG)
        acts.pack(fill="x", padx=14, pady=(10, 4))
        disabled = bt["over"]
        def mk(text, cmd, accent=False):
            b = make_button(acts, text, cmd, accent=accent, width=11)
            if disabled:
                b.configure(state="disabled", bg=PANEL3, fg=FG_DIM)
            b.pack(side="left", padx=4, pady=3)
            return b
        mk("普通攻击", self.bt_attack, accent=True)
        mk("主角技能", self.bt_skill)
        mk("伙伴技能", self.bt_companion_skill)
        mk("全队进攻", self.bt_team_attack)
        mk("使用道具", self.bt_use_item)
        mk("防御", self.bt_defend)
        mk("逃跑", self.bt_flee)
    def _bt_log(self, text):
        self.log(text)
    def _bt_reset_defend(self):
        if self.bt:
            self.bt["defending"] = False
    def _bt_refresh(self):
        self.refresh_header()
        self.show_page("battle")
    def _bt_monster_dead(self):
        if self.bt["hp"] > 0:
            return False
        self._bt_victory()
        return True
    def _bt_victory(self):
        bt = self.bt
        bt["over"] = True
        m = monsters[bt["mid"]]
        self.p["gold"] += m["reward_gold"]
        self._bt_log(f"你击败了{m['name']}！获得 {m['reward_gold']} 金币！")
        exp = m.get("exp", max(5, m["hp"] // 3))
        gain_exp(exp)
        for cid in self.p["team"]:
            gain_companion_exp(cid, max(3, exp // 2))
        key = random.choice(m["drop_table"])
        if key:
            self.p["inventory"].append(shop_item_data[key].copy())
            self._bt_log(f"怪物掉落：【{shop_item_data[key]['name']}】！")
        for cid in bt["participated"]:
            self.p["companions"][cid]["affection"] += 3
        if bt["mid"] == "demon":
            self.p["game_over"] = True
        check_quest_complete()
        bt["over"] = True
        self.refresh_header()
        self.show_page("explore")
    def _bt_player_dead(self):
        if self.p["hp"] > 0:
            return False
        self.p["hp"] = 0
        self.p["game_over"] = True
        self._bt_log("你被打倒了……游戏结束。")
        self.refresh_header()
        self._bt_game_over_screen()
        return True
    def _bt_game_over_screen(self):
        self._clear_content()
        for key, b in self.nav_buttons.items():
            b.configure(state="disabled", bg=PANEL)
        f = tk.Frame(self.content, bg=BG)
        f.pack(expand=True)
        tk.Label(f, text="游 戏 结 束", font=("Microsoft YaHei UI", 28, "bold"),
                 bg=BG, fg=DANGER).pack(pady=(120, 10))
        tk.Label(f, text="你倒下了，黑暗依旧笼罩着这片大陆……",
                 font=FONT, bg=BG, fg=FG_DIM).pack(pady=4)
        make_button(f, "读取存档", self._revive_load, accent=True, width=14).pack(pady=(20, 6))
        make_button(f, "重新开始", self._revive_restart, width=14).pack(pady=6)
    def _revive_load(self):
        for b in self.nav_buttons.values():
            b.configure(state="normal")
        self.do_load()
    def _revive_restart(self):
        for b in self.nav_buttons.values():
            b.configure(state="normal")
        self.p["game_over"] = False
        self.do_restart()
        self.show_page("explore")
    def _bt_enemy_turn(self):
        bt = self.bt
        if bt["over"]:
            return
        m = monsters[bt["mid"]]
        targets = ["player"] + [c for c in self.p["team"]
                                if self.p["companions"][c]["current_hp"] > 0]
        target = random.choice(targets)
        if target == "player":
            atk, df, mx = calc_total_stats()
            raw = max(1, m["attack"] - df)
            dmg = max(1, raw // 2) if bt["defending"] else raw
            self.p["hp"] -= dmg
            if bt["defending"]:
                self._bt_log(f"{m['name']}攻击了你，防御姿态减半伤害，受到 {dmg} 点伤害！")
            else:
                self._bt_log(f"{m['name']}攻击了你，受到 {dmg} 点伤害！")
        else:
            c = self.p["companions"][target]
            cmax, catk, cdef = calc_companion_stats(target)
            dmg = max(1, m["attack"] - cdef)
            c["current_hp"] -= dmg
            self._bt_log(f"{m['name']}攻击{c['name']}，造成 {dmg} 点伤害！")
            if c["current_hp"] <= 0:
                c["current_hp"] = 0
                self._bt_log(f"{c['name']}倒地了，本场战斗无法继续行动！")
        bt["defending"] = False
    # ---- 战斗动作 ----
    def bt_attack(self):
        if not self.bt or self.bt["over"]:
            return
        atk, df, mx = calc_total_stats()
        dmg = max(1, atk - random.randint(0, 3))
        self.bt["hp"] -= dmg
        self._bt_log(f"你发起攻击，造成 {dmg} 点伤害！")
        self._bt_after_action()
    def bt_skill(self):
        if not self.bt or self.bt["over"]:
            return
        opts = []
        for sid in self.p["skills"]:
            sk = skill_data[sid]
            opts.append((f"{sk['name']}   MP {sk['mp_cost']}   {sk['desc']}", sid))
        sid = self.ask_choice("选择技能", opts)
        if sid is None:
            return
        sk = skill_data[sid]
        if self.p["mp"] < sk["mp_cost"]:
            self._bt_log("魔力不足，无法释放技能！")
            self._bt_refresh()
            return
        self.p["mp"] -= sk["mp_cost"]
        atk, df, mx = calc_total_stats()
        if "damage" in sk:
            self.bt["hp"] -= sk["damage"]
            self._bt_log(f"释放【{sk['name']}】，造成 {sk['damage']} 点伤害！")
        if "heal" in sk:
            # 艾拉羁绊加成
            heal = sk["heal"] + self.p["affection"].get("ella", 0) // 10
            self.p["hp"] = min(mx, self.p["hp"] + heal)
            self._bt_log(f"释放【{sk['name']}】，恢复 {heal} 生命值！")
        self._bt_after_action()
    def bt_companion_skill(self):
        if not self.bt or self.bt["over"]:
            return
        alive = [cid for cid in self.p["team"] if self.p["companions"][cid]["current_hp"] > 0]
        if not alive:
            self._bt_log("队伍伙伴全部倒地，无法行动！")
            self._bt_refresh()
            return
        opts = []
        for cid in alive:
            c = self.p["companions"][cid]
            sk = companion_skill_data[c["skill"]]
            opts.append((f"{c['name']}   释放【{sk['name']}】   MP {sk['mp_cost']}", cid))
        cid = self.ask_choice("选择伙伴释放技能", opts)
        if cid is None:
            return
        c = self.p["companions"][cid]
        sk = companion_skill_data[c["skill"]]
        if c["current_mp"] < sk["mp_cost"]:
            self._bt_log(f"{c['name']}魔力不足！")
            self._bt_refresh()
            return
        c["current_mp"] -= sk["mp_cost"]
        self._bt_log(f"{c['name']}释放【{sk['name']}】！")
        if "damage" in sk:
            self.bt["hp"] -= sk["damage"]
            self._bt_log(f"造成 {sk['damage']} 点伤害！")
        if "heal" in sk:
            tgt = random.choice(alive)
            tc = self.p["companions"][tgt]
            tmax, _, _ = calc_companion_stats(tgt)
            tc["current_hp"] = min(tmax, tc["current_hp"] + sk["heal"])
            self._bt_log(f"恢复{tc['name']} {sk['heal']} 点生命值！")
        if cid not in self.bt["participated"]:
            self.bt["participated"].append(cid)
        self._bt_after_action()
    def bt_team_attack(self):
        if not self.bt or self.bt["over"]:
            return
        if not self.p["team"]:
            self._bt_log("队伍中没有伙伴。")
            self._bt_refresh()
            return
        for cid in self.p["team"]:
            c = self.p["companions"][cid]
            if c["current_hp"] <= 0:
                self._bt_log(f"{c['name']}已经倒地，无法行动！")
                continue
            cmax, catk, cdef = calc_companion_stats(cid)
            dmg = max(1, catk - random.randint(0, 2))
            self.bt["hp"] -= dmg
            self._bt_log(f"{c['name']}出手，造成 {dmg} 点伤害！")
            if cid not in self.bt["participated"]:
                self.bt["participated"].append(cid)
        self._bt_after_action()
    def bt_use_item(self):
        if not self.bt or self.bt["over"]:
            return
        usable = [(i, it) for i, it in enumerate(self.p["inventory"])
                  if it.get("type") == "consume"]
        if not usable:
            self._bt_log("没有可用的消耗品！")
            self._bt_refresh()
            return
        opts = [(f"{it['name']}   {it.get('desc', '')}", i) for i, it in usable]
        idx = self.ask_choice("使用道具", opts)
        if idx is None:
            return
        item = self.p["inventory"][idx]
        atk, df, mx = calc_total_stats()
        # 选择目标
        tgt_opts = [(f"{self.p['name']}（自己）   HP {self.p['hp']}/{mx}", "player")]
        for cid in self.p["team"]:
            c = self.p["companions"][cid]
            if c["current_hp"] > 0:
                cmax, _, _ = calc_companion_stats(cid)
                tgt_opts.append((f"{c['name']}   HP {c['current_hp']}/{cmax}   MP {c['current_mp']}/{c['base_mp']}", cid))
        target = self.ask_choice("选择使用目标", tgt_opts)
        if target is None:
            return
        if target == "player":
            if "hp" in item:
                # 莉娜羁绊加成
                val = item["hp"] + self.p["affection"].get("lina", 0) // 10
                self.p["hp"] = min(mx, self.p["hp"] + val)
                self._bt_log(f"恢复 {val} 点 HP！")
            if "mp" in item:
                self.p["mp"] = min(self.p["max_mp"], self.p["mp"] + item["mp"])
                self._bt_log(f"恢复 {item['mp']} 点 MP！")
        else:
            c = self.p["companions"][target]
            cmax, _, _ = calc_companion_stats(target)
            if "hp" in item:
                c["current_hp"] = min(cmax, c["current_hp"] + item["hp"])
                self._bt_log(f"{c['name']}恢复 {item['hp']} 点 HP！")
            if "mp" in item:
                c["current_mp"] = min(c["base_mp"], c["current_mp"] + item["mp"])
                self._bt_log(f"{c['name']}恢复 {item['mp']} 点 MP！")
        self.p["inventory"].pop(idx)
        self._bt_after_action()
    def bt_defend(self):
        if not self.bt or self.bt["over"]:
            return
        self.bt["defending"] = True
        regen = max(3, self.p["max_mp"] // 10)
        self.p["mp"] = min(self.p["max_mp"], self.p["mp"] + regen)
        self._bt_log(f"你摆出防御姿态，恢复 {regen} 点魔力（本回合受伤减半）。")
        self._bt_after_action(defending=True)
    def bt_flee(self):
        if not self.bt or self.bt["over"]:
            return
        if random.random() > 0.5:
            self._bt_log("逃跑成功！你脱离了战斗。")
            self.bt["over"] = True
            self.refresh_header()
            self.show_page("explore")
            return
        self._bt_log("逃跑失败！怪物抓住空隙发动攻击！")
        self.bt["defending"] = False
        self._bt_enemy_turn()
        if self._bt_player_dead():
            return
        self._bt_refresh()
    def _bt_after_action(self, defending=False):
        """玩家行动结算完毕：判怪物死亡 → 否则怪物回合 → 判玩家死亡 → 刷新"""
        if self.bt["over"]:
            return
        if self._bt_monster_dead():
            return
        self.bt["defending"] = bool(defending)
        self._bt_enemy_turn()
        if self._bt_player_dead():
            return
        self._bt_refresh()
def main():
    app = GameApp()
    app.mainloop()
if __name__ == "__main__":
    main()