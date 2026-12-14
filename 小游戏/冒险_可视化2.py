# -*- coding: utf-8 -*-
"""
奇幻文字RPG —— 可视化单文件版 (Tkinter) + 增强内置修改器
运行： python 冒险_可视化.py
可选： pip install Pillow  （安装后探索页显示场景横幅）
"""
import random, json, os, sys, copy as _copy, re
import tkinter as tk
from tkinter import ttk, simpledialog, messagebox

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

try:
    from PIL import Image, ImageDraw, ImageFont, ImageTk
    HAS_PIL = True
except Exception:
    HAS_PIL = False

# ============================================================
# 一、游戏数据
# ============================================================

companion_def = {
    "toren": {"name":"托伦","race":"矮人","role":"锻造师","base_hp":70,"current_hp":70,"base_atk":12,"base_def":10,"base_mp":40,"current_mp":40,"recruit_quest":"cave_iron","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"forge_strike","level":1,"exp":0,
        "dialog_low":["矿石是好东西，只要有材料，我就能打造强力装备。","别担心，我的锤子很可靠。"],
        "dialog_mid":["和你冒险很有意思，很久没有离开工坊到处走了。","如果你找到矿石，随时可以找我锻造。"],
        "dialog_high":["你是值得信赖的伙伴，我的锻造技艺，只为你而施展。","当年我离开故乡，就是想寻找能托付信任的冒险者。"]},
    "vino": {"name":"薇诺","race":"半兽人","role":"斥候","base_hp":65,"current_hp":65,"base_atk":14,"base_def":6,"base_mp":30,"current_mp":30,"recruit_quest":"forest_hunt","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"quick_shot","level":1,"exp":0,
        "dialog_low":["森林里的动静，都逃不过我的眼睛。","小心灌木丛，里面常有野兽埋伏。"],
        "dialog_mid":["跟着你旅行，比独自狩猎有趣多了。","我可以提前探查前方危险。"],
        "dialog_high":["我愿意一直跟着你，无论你去往何方。"]},
    "mor": {"name":"莫尔","race":"亡灵","role":"死灵学者","base_hp":55,"current_hp":55,"base_atk":16,"base_def":4,"base_mp":60,"current_mp":60,"recruit_quest":"ghost_library","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"shadow_bolt","level":1,"exp":0,
        "dialog_low":["死亡并非终点，只是另一种存在。","别害怕我的形态，我不会伤害同伴。"],
        "dialog_mid":["你并不惧怕亡灵，这很难得。","遗迹里藏着大量失落的魔法书。"],
        "dialog_high":["漫长岁月中，我第一次遇见愿意接纳我的人。"]},
    "fia": {"name":"菲雅","race":"海精灵","role":"水系法师","base_hp":50,"current_hp":50,"base_atk":18,"base_def":3,"base_mp":70,"current_mp":70,"recruit_quest":"river_spirit","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"water_spike","level":1,"exp":0,
        "dialog_low":["水流可以治愈，也可以摧毁敌人。","水源被污染，水里生灵会受苦。"],
        "dialog_mid":["每当看见清澈溪水，我就想起故乡的海洋。","月光花的力量可以净化污浊泉水。"],
        "dialog_high":["你守护自然的心意打动了我。"]},
    "karen": {"name":"卡伦","race":"龙裔","role":"战士","base_hp":90,"current_hp":90,"base_atk":20,"base_def":12,"base_mp":35,"current_mp":35,"recruit_quest":"dragon_egg","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"dragon_fury","level":1,"exp":0,
        "dialog_low":["龙血在我体内流淌。","魔王的黑暗力量腐蚀大地。"],
        "dialog_mid":["我一直在寻找龙族遗留的蛋。","战场上我会挡在你的身前。"],
        "dialog_high":["我愿将龙裔的力量与你并肩作战。"]},
    "lulu": {"name":"露露","race":"半身人","role":"盗贼","base_hp":45,"current_hp":45,"base_atk":13,"base_def":5,"base_mp":45,"current_mp":45,"recruit_quest":"treasure_box","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"backstab","level":1,"exp":0,
        "dialog_low":["锁具、陷阱，我都很熟悉。","不要随便相信陌生人。"],
        "dialog_mid":["跟着你不仅仅为宝物。","我可以悄悄绕过敌人探查情报。"],
        "dialog_high":["我愿意为你潜入任何危险之地。"]},
    "thern": {"name":"瑟恩","race":"树人","role":"德鲁伊","base_hp":95,"current_hp":95,"base_atk":11,"base_def":14,"base_mp":55,"current_mp":55,"recruit_quest":"save_tree","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"nature_heal","level":1,"exp":0,
        "dialog_low":["树木拥有记忆。","森林受伤，万物都会凋零。"],
        "dialog_mid":["每一朵花，每一棵草，都是自然馈赠。","我可以治愈伙伴身上的伤势。"],
        "dialog_high":["自然之力庇护你的旅途。"]},
    "hill": {"name":"希尔","race":"暗夜精灵","role":"刺客","base_hp":48,"current_hp":48,"base_atk":22,"base_def":4,"base_mp":40,"current_mp":40,"recruit_quest":"night_assassin","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"shadow_slash","level":1,"exp":0,
        "dialog_low":["阴影是我的领域。","黑暗之中危机四伏。"],
        "dialog_mid":["我厌倦了无休止的刺杀任务。","我可以一击重创敌人。"],
        "dialog_high":["暗影之刃为你出鞘。"]},
    "grot": {"name":"格罗特","race":"巨人","role":"守护者","base_hp":130,"current_hp":130,"base_atk":16,"base_def":18,"base_mp":25,"current_mp":25,"recruit_quest":"giant_trap","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"ground_slam","level":1,"exp":0,
        "dialog_low":["我力气很大，我可以保护同伴。","陷阱很危险，要小心脚下。"],
        "dialog_mid":["我曾经掉入猎人陷阱，幸好有人救了我。","战斗我站最前面。"],
        "dialog_high":["我会用身躯守护你。"]},
    "mia": {"name":"米娅","race":"翼人","role":"弓手","base_hp":52,"current_hp":52,"base_atk":19,"base_def":5,"base_mp":35,"current_mp":35,"recruit_quest":"sky_bird","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"sky_arrow","level":1,"exp":0,
        "dialog_low":["站在高处视野开阔。","云层之上，能看见很远的地方。"],
        "dialog_mid":["跟着你，我不再被束缚。","我可以在空中侦查怪物位置。"],
        "dialog_high":["我将箭矢对准一切伤害你的敌人。"]},
    "zex": {"name":"泽克斯","race":"恶魔","role":"契约者","base_hp":60,"current_hp":60,"base_atk":21,"base_def":6,"base_mp":65,"current_mp":65,"recruit_quest":"demon_pact","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"demon_fire","level":1,"exp":0,
        "dialog_low":["恶魔契约需要代价。","地狱火焰焚烧一切阻碍。"],
        "dialog_mid":["世人畏惧恶魔，但你愿意听我的故事。","黑暗力量强大，但容易失控。"],
        "dialog_high":["我愿意与你缔结平等契约。"]},
    "nora": {"name":"诺拉","race":"天使","role":"圣疗师","base_hp":58,"current_hp":58,"base_atk":10,"base_def":7,"base_mp":75,"current_mp":75,"recruit_quest":"holy_trial","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"holy_heal","level":1,"exp":0,
        "dialog_low":["圣光可以治愈伤口。","审判不是目的，救赎才是。"],
        "dialog_mid":["其实我也会疲惫。","我会治疗受伤的同伴。"],
        "dialog_high":["我愿一直为你和伙伴提供庇护。"]},
    "drake": {"name":"德雷克","race":"远古龙族","role":"龙法师","base_hp":160,"current_hp":160,"base_atk":28,"base_def":15,"base_mp":90,"current_mp":90,"recruit_quest":"dragon_peace","recruited":False,"affection":0,"equip":{"weapon":None,"armor":None},"cloth":None,"skill":"dragon_breath","level":1,"exp":0,
        "dialog_low":["龙族寿命漫长，见证无数兴衰。","魔王力量正在侵蚀这片大陆。"],
        "dialog_mid":["我厌倦战争，渴望大陆恢复和平。","龙息威力巨大，慎用。"],
        "dialog_high":["我将古老力量借你。"]},
}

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

heroine_def = {
    "lina": {
        "name":"莉娜","race":"人类","role":"青梅竹马·料理师",
        "personality":"温柔善良的村庄少女，最擅长烹饪。","hometown":"冒险者村庄",
        "fav_gift":"sweet_cake","buff_desc":"使用回复道具时，恢复量额外提升（=好感度/10）",
        "confess_line":"其实我……从很久以前就喜欢你了。今后也请让我一直陪在你身边。",
        "dialog_low":["今天也要好好吃饭呀。","你回来啦！我给你留了晚饭。","外面的世界危险吗？我会一直为你祈祷的。"],
        "dialog_mid":["看到你平安归来，我就放心了。","我学做了新的甜点，想第一个给你尝尝。","无论你去多远，村庄和我都会在这里等你回来。"],
        "dialog_high":["和你在一起的每一天，都是我珍贵的回忆。","我想一直陪在你身边。","你的梦想，就是我的梦想。"],
        "date_events":["你们在森林小径上散步，聊起童年的趣事，笑得很开心。","莉娜为你准备了亲手做的便当，味道好极了。","夕阳下，莉娜轻轻靠在你肩上，轻声说了句谢谢。"]
    },
    "ella": {
        "name":"艾拉","race":"精灵","role":"草药师",
        "personality":"清冷而优雅的精灵少女，精通草药与治疗术。","hometown":"精灵森林",
        "fav_gift":"moonlight_flower","buff_desc":"释放治愈术时，恢复量额外提升（=好感度/10）",
        "confess_line":"精灵的寿命很长，而我愿意把这漫长的时光，都交付给你。",
        "dialog_low":["森林的草药，可以疗愈许多伤痛。","你的伤要好好处理。","人类的世界，对我来说还很新鲜。"],
        "dialog_mid":["和你一起旅行的日子，让我见到了不一样的风景。","我会用我的草药，守护你的健康。","月光花在满月之夜，会发出柔和的微光。"],
        "dialog_high":["不知从何时起，我总会不自觉地想起你。","我愿意把精灵的祝福，永远给予你。","只要能待在你身边，就是我的归宿。"],
        "date_events":["你们在月光下的花海中漫步，艾拉轻轻哼起了精灵的歌谣。","艾拉采了一束野花，别在你的衣襟上。","湖畔边，艾拉凝视着你的侧脸，久久没有说话。"]
    },
    "sella": {
        "name":"塞拉","race":"人类","role":"女骑士",
        "personality":"正直而坚强的女骑士，剑术高超，恪守誓言。","hometown":"王国都城",
        "fav_gift":"practice_sword","buff_desc":"主角攻击力提升（=好感度/20）",
        "confess_line":"作为一名骑士，我发誓守护你；而作为一个人，我……想一直与你并肩。",
        "dialog_low":["要一起切磋剑术吗？","战场上，把后背交给我吧。","坚持锻炼，才能变得更强大。"],
        "dialog_mid":["你的成长，我一直看在眼里。","骑士的誓言，就是守护重要之人。","和你并肩作战，让我感到安心。"],
        "dialog_high":["我的剑，愿为你而挥。","不知不觉，你已成了我最想守护的人。","无论前方是魔王还是深渊，我都会陪你走到最后。"],
        "date_events":["你们在演武场切磋剑术，塞拉眼中满是赞许。","塞拉为你擦拭剑身，动作温柔而专注。","城墙之上，塞拉与你并肩而立，眺望远方的落日。"]
    }
}

AFFECTION_STAGES = [(0,"陌生"),(10,"相识"),(30,"友好"),(60,"亲密"),(90,"挚友"),(100,"恋人")]

monsters = {
    "slime":{"name":"史莱姆","hp":30,"attack":8,"reward_gold":20,"exp":10,"drop_table":["potion_hp","iron_sword",None]},
    "wolf":{"name":"野狼","hp":50,"attack":12,"reward_gold":35,"exp":18,"drop_table":["potion_hp","leather_armor",None,"big_hp_potion"]},
    "mushroom":{"name":"毒蘑菇怪","hp":40,"attack":10,"reward_gold":28,"exp":14,"drop_table":["potion_hp","potion_mp",None]},
    "forest_spider":{"name":"森林蜘蛛","hp":45,"attack":13,"reward_gold":32,"exp":16,"drop_table":["frost_dagger","potion_hp",None]},
    "goblin":{"name":"哥布林","hp":45,"attack":10,"reward_gold":30,"exp":15,"drop_table":["iron_sword","potion_mp",None]},
    "cave_bat":{"name":"洞穴蝙蝠","hp":35,"attack":14,"reward_gold":26,"exp":13,"drop_table":["potion_mp",None]},
    "stone_golem":{"name":"石魔像","hp":90,"attack":16,"reward_gold":70,"exp":35,"drop_table":["iron_armor","iron_ore","chain_armor"]},
    "mine_worm":{"name":"矿洞蠕虫","hp":70,"attack":15,"reward_gold":55,"exp":28,"drop_table":["iron_ore","steel_ingot","potion_hp"]},
    "skeleton":{"name":"骷髅兵","hp":65,"attack":17,"reward_gold":50,"exp":26,"drop_table":["bronze_sword","potion_hp",None]},
    "ghost":{"name":"幽魂","hp":55,"attack":19,"reward_gold":60,"exp":30,"drop_table":["shadow_knife","potion_mp"]},
    "ruin_guard":{"name":"遗迹守卫","hp":110,"attack":20,"reward_gold":95,"exp":45,"drop_table":["plate_armor","steel_ingot","big_hp_potion"]},
    "curse_mage":{"name":"诅咒法师","hp":75,"attack":24,"reward_gold":90,"exp":42,"drop_table":["mage_robe","big_mp_potion","elven_bow"]},
    "snow_wolf":{"name":"雪狼","hp":85,"attack":20,"reward_gold":75,"exp":36,"drop_table":["leather_armor","big_hp_potion",None]},
    "frost_troll":{"name":"冰霜巨魔","hp":140,"attack":26,"reward_gold":130,"exp":60,"drop_table":["ice_staff","plate_armor","big_hp_potion"]},
    "snow_yeti":{"name":"雪怪","hp":120,"attack":22,"reward_gold":110,"exp":50,"drop_table":["chain_armor","big_hp_potion"]},
    "ice_element":{"name":"冰元素","hp":95,"attack":28,"reward_gold":120,"exp":55,"drop_table":["frost_dagger","big_mp_potion"]},
    "pirate":{"name":"海盗","hp":80,"attack":21,"reward_gold":85,"exp":38,"drop_table":["bronze_sword","potion_hp","leather_armor"]},
    "sea_serpent":{"name":"海蛇","hp":130,"attack":25,"reward_gold":140,"exp":62,"drop_table":["wind_spear","big_hp_potion"]},
    "crab_monster":{"name":"巨蟹怪","hp":150,"attack":18,"reward_gold":120,"exp":55,"drop_table":["plate_armor","steel_ingot"]},
    "zombie":{"name":"僵尸","hp":100,"attack":22,"reward_gold":90,"exp":42,"drop_table":["blood_axe","potion_hp"]},
    "wraith":{"name":"怨灵","hp":85,"attack":26,"reward_gold":110,"exp":50,"drop_table":["shadow_cloak","big_mp_potion"]},
    "bone_mage":{"name":"骸骨法师","hp":105,"attack":30,"reward_gold":140,"exp":65,"drop_table":["void_scythe","big_mp_potion"]},
    "death_herald":{"name":"死神使者","hp":200,"attack":34,"reward_gold":220,"exp":100,"drop_table":["abyss_dagger","abyss_armor"]},
    "hell_hound":{"name":"地狱犬","hp":150,"attack":32,"reward_gold":160,"exp":80,"drop_table":["blood_axe","big_hp_potion"]},
    "dragon_guard":{"name":"龙裔卫兵","hp":180,"attack":36,"reward_gold":200,"exp":95,"drop_table":["titan_greatsword","titan_armor"]},
    "black_dragon":{"name":"黑龙","hp":260,"attack":40,"reward_gold":320,"exp":150,"drop_table":["dragon_axe","dragon_scale_armor"]},
    "demon":{"name":"魔王","hp":500,"attack":50,"reward_gold":9999,"exp":999,"drop_table":["celestial_blade","celestial_armor","super_hp_potion"]},
}

clothes_data = {
    "cloth01":{"name":"粗布外衣","price":100,"bonus":{}},
    "cloth02":{"name":"冒险者风衣","price":300,"bonus":{"def":1}},
    "cloth03":{"name":"贵族礼服","price":800,"bonus":{"atk":3}},
    "cloth04":{"name":"猎人皮衣","price":450,"bonus":{"def":2,"atk":1}},
    "cloth05":{"name":"精灵纱衣","price":1200,"bonus":{"def":3}},
    "cloth06":{"name":"暗黑法袍","price":1400,"bonus":{"atk":5}},
    "cloth07":{"name":"圣骑士铠甲外袍","price":1800,"bonus":{"def":5}},
    "cloth08":{"name":"水手短衫","price":350,"bonus":{"atk":1}},
    "cloth09":{"name":"雪地厚斗篷","price":900,"bonus":{"def":3}},
    "cloth10":{"name":"盗贼夜行衣","price":1100,"bonus":{"atk":6}},
    "cloth11":{"name":"龙纹战袍","price":2500,"bonus":{"atk":8,"def":6}},
    "cloth12":{"name":"天使圣袍","price":3000,"bonus":{"atk":4,"def":8}},
}

shop_item_data = {
    "potion_hp":{"name":"红药水","desc":"恢复30HP","type":"consume","hp":30,"price":30},
    "potion_mp":{"name":"蓝药水","desc":"恢复25MP","type":"consume","mp":25,"price":40},
    "big_hp_potion":{"name":"大生命药剂","desc":"恢复60HP","type":"consume","hp":60,"price":70},
    "big_mp_potion":{"name":"大魔力药剂","desc":"恢复50MP","type":"consume","mp":50,"price":80},
    "super_hp_potion":{"name":"超级生命药","desc":"恢复150HP","type":"consume","hp":150,"price":180},
    "super_mp_potion":{"name":"超级魔力药","desc":"恢复120MP","type":"consume","mp":120,"price":200},
    "wooden_staff":{"name":"新手木杖","desc":"攻击+5","type":"weapon","atk":5,"price":60},
    "iron_sword":{"name":"铁剑","desc":"攻击+8","type":"weapon","atk":8,"price":120},
    "bronze_sword":{"name":"青铜剑","desc":"攻击+11","type":"weapon","atk":11,"price":180},
    "steel_sword":{"name":"钢剑","desc":"攻击+14","type":"weapon","atk":14,"price":300},
    "frost_dagger":{"name":"寒冰匕首","desc":"攻击+16","type":"weapon","atk":16,"price":420},
    "elven_bow":{"name":"精灵长弓","desc":"攻击+18","type":"weapon","atk":18,"price":480},
    "shadow_knife":{"name":"暗影短刃","desc":"攻击+19","type":"weapon","atk":19,"price":520},
    "ice_staff":{"name":"寒冰法杖","desc":"攻击+20","type":"weapon","atk":20,"price":560},
    "flame_blade":{"name":"烈焰长剑","desc":"攻击+22","type":"weapon","atk":22,"price":650},
    "wind_spear":{"name":"疾风长枪","desc":"攻击+23","type":"weapon","atk":23,"price":700},
    "thunder_hammer":{"name":"雷霆战锤","desc":"攻击+24","type":"weapon","atk":24,"price":760},
    "holy_spear":{"name":"圣光长枪","desc":"攻击+26","type":"weapon","atk":26,"price":900},
    "blood_axe":{"name":"血饮战斧","desc":"攻击+27","type":"weapon","atk":27,"price":980},
    "void_scythe":{"name":"虚空镰刀","desc":"攻击+28","type":"weapon","atk":28,"price":1100},
    "phoenix_wand":{"name":"凤凰法杖","desc":"攻击+30","type":"weapon","atk":30,"price":1250},
    "dragon_axe":{"name":"龙鳞战斧","desc":"攻击+32","type":"weapon","atk":32,"price":1500},
    "titan_greatsword":{"name":"泰坦巨剑","desc":"攻击+35","type":"weapon","atk":35,"price":1900},
    "abyss_dagger":{"name":"深渊匕首","desc":"攻击+38","type":"weapon","atk":38,"price":2300},
    "celestial_blade":{"name":"天界圣剑","desc":"攻击+45","type":"weapon","atk":45,"price":3200},
    "cloth_robe":{"name":"布袍","desc":"防御+2","type":"armor","def":2,"price":60},
    "leather_armor":{"name":"皮甲","desc":"防御+4","type":"armor","def":4,"price":100},
    "bronze_armor":{"name":"青铜甲","desc":"防御+6","type":"armor","def":6,"price":180},
    "mage_robe":{"name":"法师长袍","desc":"防御+6","type":"armor","def":6,"price":380},
    "chain_armor":{"name":"锁子甲","desc":"防御+8","type":"armor","def":8,"price":280},
    "elf_cloak":{"name":"精灵披风","desc":"防御+9","type":"armor","def":9,"price":420},
    "shadow_cloak":{"name":"暗影斗篷","desc":"防御+10","type":"armor","def":10,"price":500},
    "iron_armor":{"name":"铁甲","desc":"防御+12","type":"armor","def":12,"price":620},
    "plate_armor":{"name":"板甲","desc":"防御+14","type":"armor","def":14,"price":750},
    "phoenix_robe":{"name":"凤凰长袍","desc":"防御+16","type":"armor","def":16,"price":1000},
    "holy_armor":{"name":"圣光铠甲","desc":"防御+18","type":"armor","def":18,"price":1600},
    "dragon_scale_armor":{"name":"龙鳞甲","desc":"防御+20","type":"armor","def":20,"price":1800},
    "abyss_armor":{"name":"深渊铠甲","desc":"防御+23","type":"armor","def":23,"price":2300},
    "titan_armor":{"name":"泰坦重甲","desc":"防御+26","type":"armor","def":26,"price":2800},
    "celestial_armor":{"name":"天界圣铠","desc":"防御+32","type":"armor","def":32,"price":3600},
    "flower_bouquet":{"name":"鲜花束","desc":"赠送女主 +10好感","type":"gift","affection":10,"key":"flower_bouquet","price":50},
    "sweet_cake":{"name":"甜点蛋糕","desc":"赠送女主 +12好感（莉娜最爱）","type":"gift","affection":12,"key":"sweet_cake","price":80},
    "moonlight_flower":{"name":"月光花束","desc":"赠送女主 +15好感（艾拉最爱）","type":"gift","affection":15,"key":"moonlight_flower","price":100},
    "practice_sword":{"name":"精制短剑","desc":"赠送女主 +20好感（塞拉最爱）","type":"gift","affection":20,"key":"practice_sword","price":200},
    "gem_pendant":{"name":"宝石吊坠","desc":"赠送女主 +25好感","type":"gift","affection":25,"key":"gem_pendant","price":300},
    "music_box":{"name":"八音盒","desc":"赠送女主 +35好感","type":"gift","affection":35,"key":"music_box","price":500},
    "dragon_scale_necklace":{"name":"龙鳞项链","desc":"赠送女主 +50好感","type":"gift","affection":50,"key":"dragon_scale_necklace","price":800},
    "iron_ore":{"name":"铁矿石","desc":"托伦锻造装备材料","type":"material","price":40},
    "steel_ingot":{"name":"钢锭","desc":"高级锻造材料","type":"material","price":120},
    "dragon_ore":{"name":"龙晶矿","desc":"顶级锻造材料","type":"material","price":400},
}

scene_data = {
    "forest_entrance":{"name":"森林入口","desc":"茂密森林的入口，能听到鸟兽声响","can_battle":["slime","wolf","mushroom","forest_spider"]},
    "village":{"name":"冒险者村庄","desc":"宁静的小村庄，有商店与居民","can_battle":[]},
    "cave":{"name":"幽暗洞穴","desc":"黑漆漆的矿洞，里面藏着矿石与危险","can_battle":["goblin","cave_bat","stone_golem","mine_worm"]},
    "ruin":{"name":"古老遗迹","desc":"破碎的古代神殿，封印着秘密","can_battle":["skeleton","ghost","ruin_guard","curse_mage"]},
    "snow":{"name":"雪原","desc":"冰天雪地的北方荒原","can_battle":["snow_wolf","frost_troll","snow_yeti","ice_element"]},
    "harbor":{"name":"港湾","desc":"渔船停靠的港口","can_battle":["pirate","sea_serpent","crab_monster"]},
    "graveyard":{"name":"墓园","desc":"寂静墓地，亡灵徘徊于此","can_battle":["zombie","wraith","bone_mage","death_herald"]},
    "dragon_unlock":{"name":"龙域","desc":"巨龙栖息之地，魔王的据点","can_battle":["hell_hound","dragon_guard","black_dragon","demon"]}
}

skill_data = {
    "power_strike":{"name":"强力一击","mp_cost":15,"damage":25,"desc":"消耗魔力打出强力一击"},
    "heal":{"name":"治愈术","mp_cost":20,"heal":30,"desc":"恢复自身生命值"}
}

npc_data = {
    "herbalist":{"name":"采药人","scene":"forest_entrance",
        "dialog":["月光花生长在森林深处的小溪旁，会散发银色微光。","采集草药时要小心毒蘑菇怪。","这片森林药材丰富。"]},
    "lost_traveler":{"name":"迷路的旅人","scene":"forest_entrance",
        "dialog":["我本想去冒险者村庄，却在森林里迷了路……","沿着一路向东走，就能看到村庄的炊烟。","谢谢你为我指路！"],"reward_gold":20,"once":True},
    "tree_spirit":{"name":"树之精灵","scene":"forest_entrance",
        "dialog":["森林能听见你的脚步声，旅人。","黑暗力量正悄悄腐蚀树根。","愿自然的祝福与你同在。"],"action":"bless_heal"},
    "elder":{"name":"村长","scene":"village",
        "dialog":["欢迎来到冒险者村庄！","如果你愿意帮忙收集月光花净化泉水，我会很感激。","洞穴大门紧锁，需要古老钥匙。","收集完3朵月光花，泉水就可以净化。"],
        "dialog_after_moonflower":["感谢你净化泉水！","黑暗力量正在蔓延。","村庄永远是你的落脚点。"]},
    "hunter":{"name":"老猎人","scene":"village",
        "dialog":["森林里野狼很多，小心一点。","听说遗迹里藏着古老宝物。","雪原在北方，那里寒冷刺骨。"],
        "dialog_after_ruin":["你已经找到了遗迹！","墓园就在遗迹附近。"],"action":"unlock_ruin"},
    "merchant":{"name":"旅行商人","scene":"village",
        "dialog":["我出售各种药品和装备。","港湾在东边。"],
        "dialog_rich":["你看起来装备精良！","需要补给随时找我。"],"action":"shop"},
    "baker":{"name":"面包师","scene":"village",
        "dialog":["刚出炉的面包，香气扑鼻！","冒险前吃顿饱饭。","给，这是刚烤好的。"],"gift_item":"potion_hp","once":True},
    "blacksmith_apprentice":{"name":"铁匠学徒","scene":"village",
        "dialog":["我师父托伦出远门了。","锻造需要铁矿石和钢锭。","请替我问好。"]},
    "village_child":{"name":"村中孩童","scene":"village",
        "dialog":["你是冒险者吗？好厉害！","能给我讲讲外面的故事吗？","我把这颗石头送给你！"],"gift_item":"iron_ore","once":True},
    "miner":{"name":"矿工","scene":"cave",
        "dialog":["这里的矿石品质不错。","矿洞蠕虫会突然钻出来。","铁矿石和钢锭都能在这里挖到。"]},
    "mysterious_merchant":{"name":"神秘商人","scene":"cave",
        "dialog":["在洞穴里摆摊，生意倒也清静。","我这里有稀奇古怪的货物。","要买点什么吗？"],"action":"shop"},
    "cave_explorer":{"name":"洞穴探险家","scene":"cave",
        "dialog":["我在地图上标记了矿石富集区。","再往里走会更危险。","传说洞穴深处藏着秘密通道。"]},
    "archaeologist":{"name":"考古学家","scene":"ruin",
        "dialog":["这座遗迹属于失落的古代文明。","遗迹深处封印与魔王有关。","北方的雪原，埋藏着更多真相。"],"action":"unlock_snow"},
    "ghost_scholar":{"name":"幽灵学者","scene":"ruin",
        "dialog":["我生前研究这片遗迹。","不要害怕，亡灵并非都是敌人。","我可以为你恢复一些魔力。"],"action":"bless_mp"},
    "snow_hunter":{"name":"雪原猎人","scene":"snow",
        "dialog":["冰霜巨魔的巢穴在雪山深处。","雪怪皮糙肉厚。","东边是港湾。"],"action":"unlock_harbor"},
    "snow_maiden":{"name":"雪女","scene":"snow",
        "dialog":["这片雪原是我的故乡。","你的善意，我能感受到。","愿冰雪庇护你前行。"],"action":"bless_def"},
    "ice_merchant":{"name":"冰晶商人","scene":"snow",
        "dialog":["我在雪原采集冰晶。","要不要看看我的货物？","雪原的怪物身上有不少好东西。"],"action":"shop"},
    "captain":{"name":"老船长","scene":"harbor",
        "dialog":["我年轻的时候，驾船远航过许多地方。","港湾南边有片墓园。","海上风浪再大，也大不过人心。"],"action":"unlock_graveyard"},
    "fisherman":{"name":"渔夫","scene":"harbor",
        "dialog":["海蛇最近很猖獗。","巨蟹怪的钳子能夹断缆绳。","今天收获不错，分你一条鱼。"],"gift_item":"potion_hp","once":True},
    "sea_merchant":{"name":"海上商人","scene":"harbor",
        "dialog":["我从海外带回许多稀有货物。","要看看吗？","金币带够了吗？"],"action":"shop"},
    "gravekeeper":{"name":"守墓人","scene":"graveyard",
        "dialog":["这里是亡者安息之地。","死神使者是魔王的爪牙。","击败墓园深处的邪恶，通往龙域的道路就会显现。"],"action":"unlock_dragon"},
    "undead_priest":{"name":"亡灵牧师","scene":"graveyard",
        "dialog":["我以圣光安抚亡魂。","你的队伍中若有人受伤，我可以帮忙。","愿圣光与你同在。"],"action":"heal_team"},
    "dragon_elder":{"name":"龙族长老","scene":"dragon_unlock",
        "dialog":["年轻的勇者，你终于来到了龙域。","黑龙被魔王腐蚀了心智。","击败黑龙与魔王。"],"action":"bless_all"},
    "fallen_hero":{"name":"堕落的勇士","scene":"dragon_unlock",
        "dialog":["我曾挑战魔王，却败于黑暗之下。","不要重蹈我的覆辙。","这把武器，或许能帮到你。"],"gift_item":"phoenix_wand","once":True}
}

# ============================================================
# 二、玩家与逻辑
# ============================================================

player = {
    "name":"", "level":1, "exp":0, "next_exp":100,
    "hp":100, "max_hp":100, "mp":50, "max_mp":50,
    "base_attack":15, "base_defense":5, "gold":500,
    "inventory":[], "location":"forest_entrance",
    "has_key":False, "game_over":False, "demon_defeated":False,
    "quest_list":[], "quest_moonflower":False, "moonflower_count":0, "moonflower_done":False,
    "affection":{"lina":0,"ella":0,"sella":0},
    "heroine_confess":{"lina":False,"ella":False,"sella":False},
    "npc_affection":{"elder":0,"hunter":0,"merchant":0},
    "npc_once":{}, "npc_gift_got":{},
    "companions":companion_def,
    "team":[], "owned_clothes":[],
    "wearing":{"player":None,"lina":None,"ella":None,"sella":None},
    "equip":{"weapon":None,"armor":None},
    "skills":["power_strike","heal"],
    "cave_unlock":False, "village_unlock":True, "ruin_unlock":False,
    "snow_unlock":False, "harbor_unlock":False, "graveyard_unlock":False, "dragon_unlock":False,
    "have_iron_ore":False
}

def calc_total_stats():
    atk = player["base_attack"]
    df = player["base_defense"]
    mx = player["max_hp"]
    if player["equip"]["weapon"]: atk += player["equip"]["weapon"]["atk"]
    if player["equip"]["armor"]: df += player["equip"]["armor"]["def"]
    cid = player["wearing"].get("player")
    if cid and cid in clothes_data:
        b = clothes_data[cid].get("bonus", {})
        atk += b.get("atk", 0); df += b.get("def", 0)
    atk += player["affection"].get("sella", 0) // 20
    return atk, df, mx

def calc_companion_stats(cid):
    c = player["companions"][cid]
    mx, atk, df = c["base_hp"], c["base_atk"], c["base_def"]
    if c["equip"]["weapon"]: atk += c["equip"]["weapon"]["atk"]
    if c["equip"]["armor"]: df += c["equip"]["armor"]["def"]
    return mx, atk, df

def affection_stage(hid, aff):
    if player.get("heroine_confess", {}).get(hid): return "恋人"
    stage = "陌生"
    for need, name in AFFECTION_STAGES:
        if aff >= need: stage = name
    if aff >= 100: stage = "挚友(可告白)"
    return stage

# ============================================================
# 三、GUI 配置
# ============================================================

BG="#12121a"; PANEL="#1b1b26"; PANEL2="#23232f"; PANEL3="#2c2c3a"
BORDER="#3a3a4d"; FG="#e6e6f0"; FG_DIM="#9a9ab0"; GOLD="#d4af37"
HP_COLOR="#d9534f"; MP_COLOR="#4a90d9"; EXP_COLOR="#6ab04c"
ACCENT="#7c5cff"; ACCENT_D="#5b3fd6"; DANGER="#e05555"; OK_COLOR="#4caf7d"
FONT=("Microsoft YaHei UI",10); FONT_B=("Microsoft YaHei UI",10,"bold")
FONT_T=("Microsoft YaHei UI",15,"bold"); FONT_S=("Microsoft YaHei UI",9)

SCENE_COLORS = {
    "forest_entrance":((24,66,40),(78,150,88)),
    "village":((88,54,24),(196,142,72)),
    "cave":((22,20,34),(74,68,108)),
    "ruin":((20,52,56),(92,148,148)),
    "snow":((54,78,104),(198,220,240)),
    "harbor":((14,46,78),(66,138,190)),
    "graveyard":((34,22,48),(108,78,148)),
    "dragon_unlock":((64,14,14),(188,68,48)),
}

_EMOJI_RE = re.compile("[\U0001F000-\U0001FAFF\U00002600-\U000027BF\U00002B00-\U00002BFF\U0000FE00-\U0000FE0F\U0001F1E6-\U0001F1FF\U0000200D]+", flags=re.UNICODE)
def clean(text): return _EMOJI_RE.sub("", str(text)).strip()

def _dpi():
    try:
        import ctypes
        try: ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception: ctypes.windll.user32.SetProcessDPIAware()
    except Exception: pass
_dpi()
SCALE = 1.0
def px(n): return int(round(n * SCALE))

_APP = None
INITIAL_STATE = _copy.deepcopy(player)

# ============================================================
# 四、通用组件
# ============================================================

class StatBar(tk.Canvas):
    def __init__(self, parent, width=170, height=16, color=HP_COLOR):
        w, h = px(width), px(height)
        super().__init__(parent, width=w, height=h, bg=PANEL, highlightthickness=0, bd=0)
        self._barw, self._barh = w, h
        self._fill = self.create_rectangle(0, 0, 0, h, fill=color, outline="")
        self._text = self.create_text(w // 2, h // 2, text="", fill="#ffffff",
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
    if width: b.configure(width=width)
    hover = ACCENT_D if accent else (PANEL3 if not danger else "#c04444")
    b.bind("<Enter>", lambda e: b.configure(bg=hover))
    b.bind("<Leave>", lambda e: b.configure(bg=bg))
    return b

def make_tree(parent, columns, widths, height=12):
    t = ttk.Treeview(parent, columns=columns, show="headings", height=height)
    for c, w in zip(columns, widths):
        t.heading(c, text=c); t.column(c, width=px(w), anchor="w")
    return t

def load_font(size):
    if not HAS_PIL: return None
    for p in (r"C:\Windows\Fonts\msyhbd.ttc", r"C:\Windows\Fonts\msyh.ttc",
              r"C:\Windows\Fonts\simhei.ttf"):
        if os.path.exists(p):
            try: return ImageFont.truetype(p, size)
            except Exception: pass
    try: return ImageFont.load_default()
    except Exception: return None

def make_banner(scene_id, w=880, h=118):
    if not HAS_PIL: return None
    w, h = px(w), px(h)
    c1, c2 = SCENE_COLORS.get(scene_id, ((30,30,44),(84,84,116)))
    img = Image.new("RGB", (w, h), c1)
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        col = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=col)
    try:
        nm = scene_data[scene_id]["name"]; ds = scene_data[scene_id]["desc"]
    except Exception:
        nm, ds = scene_id, ""
    f1 = load_font(px(30)); f2 = load_font(px(14))
    try:
        d.text((px(26), h // 2 - px(12)), nm, font=f1, fill=(255,255,255), anchor="lm")
        d.text((px(28), h // 2 + px(26)), ds, font=f2, fill=(235,235,245), anchor="lm")
    except Exception: pass
    return ImageTk.PhotoImage(img)

# ============================================================
# 五、主应用
# ============================================================

class GameApp(tk.Tk):
    def __init__(self):
        super().__init__()
        global _APP, SCALE
        _APP = self
        self.p = player
        self._banner_ref = None
        self.bt = None
        self.title("奇幻文字RPG · 图形版")
        try: SCALE = max(1.0, self.winfo_fpixels("1i") / 96.0)
        except Exception: SCALE = 1.0
        self.geometry(f"{px(1200)}x{px(780)}")
        self.minsize(px(1040), px(680))
        self.configure(bg=BG)
        self._setup_style()
        self._build_layout()
        name = simpledialog.askstring("冒险开始", "请输入你的冒险者名字：",
                                       initialvalue="冒险者", parent=self) or "冒险者"
        self._new_game(name)
        self.show_page("explore")
        self.protocol("WM_DELETE_WINDOW", self.destroy)

    # ---------- 样式 ----------
    def _setup_style(self):
        st = ttk.Style(self)
        try: st.theme_use("clam")
        except Exception: pass
        st.configure("Treeview", background=PANEL2, fieldbackground=PANEL2,
                     foreground=FG, rowheight=26, borderwidth=0, font=FONT_S)
        st.configure("Treeview.Heading", background=PANEL3, foreground=GOLD,
                     relief="flat", font=FONT_S)
        st.map("Treeview", background=[("selected", ACCENT)],
               foreground=[("selected", "#ffffff")])
        st.configure("TScrollbar", background=PANEL2, troughcolor=BG,
                     bordercolor=BG, arrowcolor=FG_DIM)
        st.configure("TNotebook", background=BG, borderwidth=0)
        st.configure("TNotebook.Tab", background=PANEL2, foreground=FG_DIM,
                     padding=(14,6), font=FONT_S, borderwidth=0)
        st.map("TNotebook.Tab",
               background=[("selected", ACCENT), ("active", PANEL3)],
               foreground=[("selected", "#ffffff")])
        st.configure("TCombobox", fieldbackground=PANEL2, background=PANEL2,
                     foreground=FG, arrowcolor=FG, bordercolor=BORDER,
                     selectbackground=PANEL2, selectforeground=FG)
        self.option_add("*TCombobox*Listbox.background", PANEL2)
        self.option_add("*TCombobox*Listbox.foreground", FG)
        self.option_add("*TCombobox*Listbox.selectBackground", ACCENT)
        self.option_add("*TCombobox*Listbox.selectForeground", "#ffffff")

    # ---------- 布局 ----------
    def _build_layout(self):
        self.header = tk.Frame(self, bg=PANEL, height=px(76))
        self.header.pack(side="top", fill="x"); self.header.pack_propagate(False)
        self._build_header()
        self.logpanel = tk.Frame(self, bg=PANEL, height=px(150))
        self.logpanel.pack(side="bottom", fill="x"); self.logpanel.pack_propagate(False)
        self._build_log()
        self.body = tk.Frame(self, bg=BG); self.body.pack(side="top", fill="both", expand=True)
        self.sidebar = tk.Frame(self.body, bg=PANEL, width=px(168))
        self.sidebar.pack(side="left", fill="y"); self.sidebar.pack_propagate(False)
        self._build_sidebar()
        self.content = tk.Frame(self.body, bg=BG)
        self.content.pack(side="right", fill="both", expand=True)

    def _build_header(self):
        left = tk.Frame(self.header, bg=PANEL); left.pack(side="left", padx=14, pady=8)
        self.lbl_name = tk.Label(left, text="", font=FONT_T, bg=PANEL, fg=GOLD); self.lbl_name.pack(anchor="w")
        self.lbl_loc = tk.Label(left, text="", font=FONT_S, bg=PANEL, fg=FG_DIM); self.lbl_loc.pack(anchor="w")
        mid = tk.Frame(self.header, bg=PANEL); mid.pack(side="left", padx=18, pady=6)
        self.bar_hp = StatBar(mid, 190, 16, HP_COLOR); self.bar_hp.pack(anchor="w", pady=2)
        self.bar_mp = StatBar(mid, 190, 16, MP_COLOR); self.bar_mp.pack(anchor="w", pady=2)
        mid2 = tk.Frame(self.header, bg=PANEL); mid2.pack(side="left", padx=10, pady=6)
        self.bar_exp = StatBar(mid2, 190, 16, EXP_COLOR); self.bar_exp.pack(anchor="w", pady=2)
        self.lbl_stat = tk.Label(mid2, text="", font=FONT_S, bg=PANEL, fg=FG_DIM); self.lbl_stat.pack(anchor="w", pady=2)
        right = tk.Frame(self.header, bg=PANEL); right.pack(side="right", padx=16)
        self.lbl_gold = tk.Label(right, text="", font=("Microsoft YaHei UI",13,"bold"), bg=PANEL, fg=GOLD)
        self.lbl_gold.pack(anchor="e")

    def _build_log(self):
        top = tk.Frame(self.logpanel, bg=PANEL); top.pack(fill="x")
        tk.Label(top, text="冒险日志", font=FONT_S, bg=PANEL, fg=GOLD).pack(side="left", padx=10, pady=2)
        make_button(top, "清空", self._clear_log, width=6, font=FONT_S).pack(side="right", padx=6, pady=2)
        wrap = tk.Frame(self.logpanel, bg=PANEL); wrap.pack(fill="both", expand=True, padx=6, pady=(0,6))
        sb = ttk.Scrollbar(wrap); sb.pack(side="right", fill="y")
        self.logtext = tk.Text(wrap, bg="#0e0e15", fg=FG, font=FONT_S, relief="flat",
                               wrap="word", yscrollcommand=sb.set, state="disabled",
                               padx=8, pady=4)
        self.logtext.pack(side="left", fill="both", expand=True)
        sb.configure(command=self.logtext.yview)
        self.logtext.tag_configure("ok", foreground=OK_COLOR)
        self.logtext.tag_configure("bad", foreground=DANGER)
        self.logtext.tag_configure("warn", foreground="#e0a94a")

    def _build_sidebar(self):
        tk.Label(self.sidebar, text="菜  单", font=FONT_B, bg=PANEL, fg=FG_DIM).pack(pady=(12,6))
        items = [
            ("explore","探索场景"),("move","场景移动"),("inventory","背包"),
            ("shop","道具商店"),("clothes","服装店"),("heroine","女主养成"),
            ("companion","伙伴管理"),("npc","NPC 互动"),("quest","任务日志"),
            ("camp","营地休息"),("status","角色状态"),("cheat","内置修改器"),
            ("save","存档 / 读档"),
        ]
        self.nav_buttons = {}
        for key, label in items:
            b = tk.Button(self.sidebar, text=label, font=FONT, bg=PANEL, fg=FG,
                          activebackground=ACCENT, activeforeground="#ffffff",
                          relief="flat", bd=0, anchor="w", padx=18, pady=8,
                          cursor="hand2", command=lambda k=key: self.show_page(k))
            b.pack(fill="x")
            self.nav_buttons[key] = b

    # ---------- 日志 ----------
    def log(self, text):
        if not text: return
        raw = str(text)
        tag = None
        if any(k in raw for k in ("❌","失败","不足","无法","被打倒","倒地")): tag = "bad"
        elif any(k in raw for k in ("✅","🎉","获得","成功","加入","完成","恢复")): tag = "ok"
        elif any(k in raw for k in ("⚠","遭遇","解锁")): tag = "warn"
        try:
            self.logtext.configure(state="normal")
            self.logtext.insert("end", clean(raw) + "\n", tag or ())
            self.logtext.see("end")
            self.logtext.configure(state="disabled")
        except Exception: pass

    def _clear_log(self):
        self.logtext.configure(state="normal")
        self.logtext.delete("1.0","end")
        self.logtext.configure(state="disabled")

    # ---------- 页面切换 ----------
    def _clear_content(self):
        for w in self.content.winfo_children(): w.destroy()

    def show_page(self, name):
        for k, b in self.nav_buttons.items():
            b.configure(bg=(ACCENT if k == name else PANEL))
        self._clear_content()
        fn = getattr(self, "page_" + name, None)
        if fn: fn()
        self.refresh_header()

    def refresh_header(self):
        p = self.p
        atk, df, mx = calc_total_stats()
        self.lbl_name.configure(text=f"{p['name']}   Lv.{p.get('level',1)}")
        self.lbl_loc.configure(text=f"当前位置：{scene_data[p['location']]['name']}    攻击 {atk} / 防御 {df}")
        self.bar_hp.set(p["hp"]/max(1,mx), f"HP  {p['hp']} / {mx}")
        self.bar_mp.set(p["mp"]/max(1,p["max_mp"]), f"MP  {p['mp']} / {p['max_mp']}")
        self.bar_exp.set(p.get("exp",0)/max(1,p.get("next_exp",100)),
                         f"EXP  {p.get('exp',0)} / {p.get('next_exp',100)}")
        self.lbl_stat.configure(text=f"金币 {p['gold']}   队伍 {len(p['team'])} 人   背包 {len(p['inventory'])} 件")
        self.lbl_gold.configure(text=f"◆ {p['gold']} G")

    # ---------- 新游戏 / 存档 ----------
    def _new_game(self, name):
        snap = _copy.deepcopy(INITIAL_STATE)
        self.p.clear(); self.p.update(snap)
        self.p["name"] = name
        self.p["inventory"].append({"name":"古老钥匙","desc":"洞穴大门钥匙","type":"quest"})
        self.p["has_key"] = True

    def do_save(self):
        try:
            with open("save.json","w",encoding="utf-8") as f:
                json.dump(_copy.deepcopy(self.p), f, ensure_ascii=False, indent=2)
            self.log("存档成功，已保存到 save.json")
            messagebox.showinfo("存档","存档成功！",parent=self)
        except Exception as e:
            self.log(f"存档失败：{e}"); messagebox.showerror("存档失败",str(e),parent=self)

    def do_load(self):
        if not os.path.exists("save.json"):
            self.log("没有找到存档文件！")
            messagebox.showwarning("读档","没有找到 save.json 存档文件。",parent=self); return
        try:
            with open("save.json","r",encoding="utf-8") as f:
                loaded = json.load(f)
            def fill(base, src):
                for k in base:
                    if k not in src: src[k] = _copy.deepcopy(base[k])
                    if isinstance(base[k], dict) and isinstance(src.get(k), dict): fill(base[k], src[k])
            fill(INITIAL_STATE, loaded)
            for cid, c in loaded["companions"].items():
                c.setdefault("current_hp", c["base_hp"]); c.setdefault("current_mp", c["base_mp"])
                c.setdefault("level",1); c.setdefault("exp",0); c.setdefault("recruited",False)
                c.setdefault("affection",0); c.setdefault("equip",{"weapon":None,"armor":None})
            loaded.setdefault("heroine_confess",{"lina":False,"ella":False,"sella":False})
            loaded.setdefault("npc_once",{}); loaded.setdefault("npc_gift_got",{})
            loaded.setdefault("demon_defeated", False)
            player.clear(); player.update(loaded)
        except Exception as e:
            self.log(f"读档失败：{e}"); messagebox.showerror("读档失败",str(e),parent=self); return
        self.p = player
        self.show_page("explore")
        self.log("读档成功！")

    # ---------- 模态选择框 ----------
    def ask_choice(self, title, options, prompt=""):
        dlg = tk.Toplevel(self); dlg.title(title); dlg.configure(bg=BG)
        dlg.transient(self); dlg.grab_set(); dlg.resizable(False, False)
        tk.Label(dlg, text=title, font=FONT_B, bg=BG, fg=GOLD).pack(padx=20, pady=(16,4))
        if prompt:
            tk.Label(dlg, text=prompt, font=FONT_S, bg=BG, fg=FG_DIM,
                     wraplength=px(380), justify="left").pack(padx=20, pady=(0,8))
        res = {"v":None,"picked":False}
        def pick(v): res["v"]=v; res["picked"]=True; dlg.destroy()
        body = tk.Frame(dlg, bg=BG); body.pack(fill="both", expand=True, padx=16)
        for label, value in options:
            make_button(body, label, lambda v=value: pick(v), width=44).pack(pady=2, fill="x")
        if not options:
            tk.Label(body, text="（没有可选项）", font=FONT_S, bg=BG, fg=FG_DIM).pack(pady=8)
        make_button(dlg, "取消", dlg.destroy, width=44).pack(padx=16, pady=(10,16), fill="x")
        self.wait_window(dlg)
        return res["v"] if res["picked"] else None

    # ============================================================
    # 探索
    # ============================================================
    def page_explore(self):
        sid = self.p["location"]
        photo = make_banner(sid)
        if photo is not None:
            self._banner_ref = photo
            tk.Label(self.content, image=photo, bg=BG).pack(fill="x", padx=14, pady=(14,6))
        else:
            head = tk.Frame(self.content, bg=PANEL2); head.pack(fill="x", padx=14, pady=(14,6))
            tk.Label(head, text=scene_data[sid]["name"], font=FONT_T,
                     bg=PANEL2, fg=GOLD).pack(anchor="w", padx=16, pady=10)
        bar = tk.Frame(self.content, bg=BG); bar.pack(fill="x", padx=14, pady=6)
        make_button(bar, "开始探索", self.do_explore, accent=True,
                    font=("Microsoft YaHei UI",11,"bold"), width=14).pack(side="left")
        make_button(bar, "移动场景", lambda: self.show_page("move"), width=10).pack(side="left", padx=8)
        make_button(bar, "营地休息", lambda: self.show_page("camp"), width=10).pack(side="left")
        cols = tk.Frame(self.content, bg=BG); cols.pack(fill="both", expand=True, padx=14, pady=6)
        left = tk.Frame(cols, bg=PANEL); left.pack(side="left", fill="both", expand=True)
        tk.Label(left, text="出没的怪物", font=FONT_B, bg=PANEL, fg=GOLD).pack(anchor="w", padx=12, pady=(10,4))
        mons = scene_data[sid]["can_battle"]
        if mons:
            for mid in mons:
                m = monsters[mid]
                r = tk.Frame(left, bg=PANEL); r.pack(fill="x", padx=12, pady=1)
                tk.Label(r, text=f"● {m['name']}", font=FONT_S, bg=PANEL, fg=FG,
                         width=10, anchor="w").pack(side="left")
                tk.Label(r, text=f"HP {m['hp']}  攻击 {m['attack']}",
                         font=FONT_S, bg=PANEL, fg=FG_DIM).pack(side="left")
        else:
            tk.Label(left, text="这里是安全区域。", font=FONT_S, bg=PANEL, fg=FG_DIM).pack(anchor="w", padx=12, pady=6)
        right = tk.Frame(cols, bg=PANEL); right.pack(side="left", fill="both", expand=True, padx=(10,0))
        tk.Label(right, text="随行队伍", font=FONT_B, bg=PANEL, fg=GOLD).pack(anchor="w", padx=12, pady=(10,4))
        if self.p["team"]:
            for cid in self.p["team"]:
                c = self.p["companions"][cid]
                cmax, catk, cdef = calc_companion_stats(cid)
                r = tk.Frame(right, bg=PANEL); r.pack(fill="x", padx=12, pady=2)
                tk.Label(r, text="◆ "+c["name"], font=FONT_S, bg=PANEL, fg=FG,
                         width=8, anchor="w").pack(side="left")
                b = StatBar(r, 120, 12, HP_COLOR); b.pack(side="left")
                b.set(c["current_hp"]/max(1,cmax), f"{c['current_hp']}/{cmax}")
        else:
            tk.Label(right, text="暂无伙伴同行。", font=FONT_S, bg=PANEL, fg=FG_DIM).pack(anchor="w", padx=12, pady=6)

    def do_explore(self):
        p = self.p; sid = p["location"]; s = scene_data[sid]
        self.log(f"—— 探索【{s['name']}】 ——"); self.log(s["desc"])
        if sid == "forest_entrance" and p["quest_moonflower"] and random.random() < 0.4:
            p["moonflower_count"] += 1
            self.log(f"你找到了月光花！当前收集 {p['moonflower_count']}/3")
        if sid == "cave" and not p["have_iron_ore"]:
            self.log("你在洞穴深处找到了一块珍贵铁矿石！")
            p["have_iron_ore"] = True
            p["inventory"].append({"name":"优质铁矿石","desc":"托伦任务需要的矿石","type":"quest"})
        if sid == "forest_entrance" and p["has_key"] and not p["cave_unlock"]:
            self.log("你拿出古老钥匙，幽暗洞穴解锁！")
            p["cave_unlock"] = True
        # 招募任务检查
        for q in p["quest_list"]:
            if q["complete"]: continue
            if q["id"] == "cave_iron" and p["have_iron_ore"] and q["progress"] < q["target"]:
                q["progress"] = 1
            for cid, comp in p["companions"].items():
                if comp["recruit_quest"] == q["id"] and q["progress"] >= q["target"]:
                    q["complete"] = True; comp["recruited"] = True
                    if cid not in p["team"]: p["team"].append(cid)
                    self.log(f"任务完成！【{q['desc']}】，{comp['name']}加入队伍！")
        if p["quest_moonflower"] and p["moonflower_count"] >= 3 and not p["moonflower_done"]:
            self.log("月光花任务完成！泉水被净化。")
            p["quest_moonflower"] = False; p["moonflower_done"] = True
        if s["can_battle"] and random.random() < 0.4:
            self.start_battle(random.choice(s["can_battle"])); return
        self.log("四处搜寻，没有发现危险。")
        self.show_page("explore")

    # ============================================================
    # 场景移动
    # ============================================================
    def page_move(self):
        tk.Label(self.content, text="场景移动", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16,2))
        tk.Label(self.content, text="选择要前往的区域", font=FONT_S, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18)
        wrap = tk.Frame(self.content, bg=BG); wrap.pack(fill="both", expand=True, padx=14, pady=12)
        lock_map = {"cave":"cave_unlock","ruin":"ruin_unlock","snow":"snow_unlock",
                    "harbor":"harbor_unlock","graveyard":"graveyard_unlock","dragon_unlock":"dragon_unlock"}
        for sid, s in scene_data.items():
            unlocked = self.p.get(lock_map.get(sid,""), True) if sid in lock_map else True
            card = tk.Frame(wrap, bg=PANEL); card.pack(fill="x", pady=3)
            mark = "●" if sid == self.p["location"] else "○"
            tk.Label(card, text=f"{mark} {s['name']}", font=FONT_B, bg=PANEL,
                     fg=(GOLD if sid == self.p["location"] else FG),
                     width=12, anchor="w").pack(side="left", padx=12, pady=8)
            tk.Label(card, text=s["desc"], font=FONT_S, bg=PANEL, fg=FG_DIM,
                     anchor="w").pack(side="left", fill="x", expand=True)
            if unlocked:
                state = "（当前所在）" if sid == self.p["location"] else "前往"
                b = make_button(card, state, lambda x=sid: self.do_move(x), width=8)
                if sid == self.p["location"]: b.configure(state="disabled", bg=PANEL3, fg=FG_DIM)
                b.pack(side="right", padx=12, pady=6)
            else:
                tk.Label(card, text="未解锁", font=FONT_S, bg=PANEL, fg=DANGER).pack(side="right", padx=12)

    def do_move(self, sid):
        self.p["location"] = sid
        self.log(f"你来到了【{scene_data[sid]['name']}】")
        self.show_page("explore")

    # ============================================================
    # 背包
    # ============================================================
    def page_inventory(self):
        tk.Label(self.content, text="背包", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16,2))
        tk.Label(self.content, text=f"共 {len(self.p['inventory'])} 件物品",
                 font=FONT_S, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18)
        wrap = tk.Frame(self.content, bg=BG); wrap.pack(fill="both", expand=True, padx=14, pady=10)
        self.inv_tree = make_tree(wrap, ("名称","类型","说明"), (170,80,380), height=13)
        self.inv_tree.pack(side="left", fill="both", expand=True)
        sb = ttk.Scrollbar(wrap, command=self.inv_tree.yview); sb.pack(side="left", fill="y")
        self.inv_tree.configure(yscrollcommand=sb.set)
        type_cn = {"consume":"消耗品","weapon":"武器","armor":"防具","gift":"礼物","material":"材料","quest":"任务道具"}
        for i, it in enumerate(self.p["inventory"]):
            self.inv_tree.insert("", "end", iid=str(i),
                                 values=(it["name"], type_cn.get(it.get("type"),"其他"), it.get("desc","")))
        if self.p["inventory"]: self.inv_tree.selection_set("0")
        side = tk.Frame(self.content, bg=BG); side.pack(fill="x", padx=14, pady=(0,12))
        make_button(side, "使用 / 装备", self.inv_use, accent=True, width=12).pack(side="left")
        make_button(side, "丢弃", self.inv_drop, danger=True, width=8).pack(side="left", padx=8)
        make_button(side, "刷新", lambda: self.show_page("inventory"), width=8).pack(side="left")

    def _inv_selected(self):
        sel = self.inv_tree.selection()
        if not sel:
            messagebox.showinfo("提示","请先选择一件物品。",parent=self); return None
        return int(sel[0])

    def inv_use(self):
        idx = self._inv_selected()
        if idx is None or idx >= len(self.p["inventory"]): return
        it = self.p["inventory"][idx]; t = it.get("type")
        if t == "consume":
            atk, df, mx = calc_total_stats(); msgs = []
            if "hp" in it:
                v = it["hp"] + self.p["affection"].get("lina",0)//10
                self.p["hp"] = min(mx, self.p["hp"]+v); msgs.append(f"恢复{v}HP")
            if "mp" in it:
                self.p["mp"] = min(self.p["max_mp"], self.p["mp"]+it["mp"]); msgs.append(f"恢复{it['mp']}MP")
            self.p["inventory"].pop(idx)
            self.log(f"使用【{it['name']}】，"+"，".join(msgs) if msgs else f"使用了{it['name']}")
        elif t in ("weapon","armor"):
            slot = "weapon" if t == "weapon" else "armor"
            old = self.p["equip"][slot]
            self.p["equip"][slot] = it; self.p["inventory"].pop(idx)
            if old: self.p["inventory"].append(old); self.log(f"装备【{it['name']}】，换下【{old['name']}】")
            else: self.log(f"装备【{it['name']}】")
        elif t == "gift":
            self.log("这是礼物，请在「女主养成」中赠送。")
        else:
            self.log(f"【{it['name']}】无法直接使用。")
        self.show_page("inventory")

    def inv_drop(self):
        idx = self._inv_selected()
        if idx is None or idx >= len(self.p["inventory"]): return
        it = self.p["inventory"][idx]
        if it.get("type") == "quest":
            self.log(f"【{it['name']}】是任务道具，不能丢弃！"); return
        if not messagebox.askyesno("丢弃", f"确定丢弃【{it['name']}】？", parent=self): return
        self.p["inventory"].pop(idx); self.log(f"丢弃了【{it['name']}】")
        self.show_page("inventory")

    # ============================================================
    # 道具商店
    # ============================================================
    def page_shop(self):
        tk.Label(self.content, text="道具商店", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16,2))
        tk.Label(self.content, text="选中物品后点击购买", font=FONT_S, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18)
        wrap = tk.Frame(self.content, bg=BG); wrap.pack(fill="both", expand=True, padx=14, pady=10)
        self.shop_tree = make_tree(wrap, ("名称","效果","价格"), (190,300,90), height=13)
        self.shop_tree.pack(side="left", fill="both", expand=True)
        sb = ttk.Scrollbar(wrap, command=self.shop_tree.yview); sb.pack(side="left", fill="y")
        self.shop_tree.configure(yscrollcommand=sb.set)
        order = ["consume","weapon","armor","gift","material"]
        keys = sorted(shop_item_data.keys(),
                      key=lambda k: (order.index(shop_item_data[k].get("type","material"))
                                     if shop_item_data[k].get("type") in order else 99))
        for k in keys:
            it = shop_item_data[k]
            self.shop_tree.insert("", "end", iid=k,
                                  values=(it["name"], it.get("desc",""), f"{it['price']} G"))
        side = tk.Frame(self.content, bg=BG); side.pack(fill="x", padx=14, pady=(0,12))
        make_button(side, "购买", self.shop_buy, accent=True, width=10).pack(side="left")
        tk.Label(side, text=f"当前金币：{self.p['gold']} G", font=FONT_B, bg=BG, fg=GOLD).pack(side="left", padx=14)

    def shop_buy(self):
        sel = self.shop_tree.selection()
        if not sel:
            messagebox.showinfo("提示","请先选择物品。",parent=self); return
        k = sel[0]; it = shop_item_data[k]
        if self.p["gold"] < it["price"]:
            self.log(f"金币不足，无法购买【{it['name']}】。"); return
        self.p["gold"] -= it["price"]
        self.p["inventory"].append(it.copy())
        self.log(f"购买了【{it['name']}】，花费 {it['price']} 金币。")
        self.show_page("shop")

    # ============================================================
    # 服装店
    # ============================================================
    def page_clothes(self):
        tk.Label(self.content, text="服装店", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16,2))
        tk.Label(self.content, text="购买后可为主角或女主换装", font=FONT_S, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18)
        wrap = tk.Frame(self.content, bg=BG); wrap.pack(fill="both", expand=True, padx=14, pady=10)
        self.cloth_tree = make_tree(wrap, ("名称","属性加成","价格","状态"), (170,150,90,100), height=11)
        self.cloth_tree.pack(side="left", fill="both", expand=True)
        sb = ttk.Scrollbar(wrap, command=self.cloth_tree.yview); sb.pack(side="left", fill="y")
        self.cloth_tree.configure(yscrollcommand=sb.set)
        for cid, c in clothes_data.items():
            b = c.get("bonus", {})
            bstr = "  ".join(f"{k}+{v}" for k,v in b.items()) if b else "无加成"
            owned = "已拥有" if cid in self.p["owned_clothes"] else "未购买"
            self.cloth_tree.insert("", "end", iid=cid, values=(c["name"], bstr, f"{c['price']} G", owned))
        if clothes_data:
            self.cloth_tree.selection_set(next(iter(clothes_data)))
        side = tk.Frame(self.content, bg=BG); side.pack(fill="x", padx=14, pady=(0,12))
        make_button(side, "购买", self.cloth_buy, accent=True, width=10).pack(side="left")
        make_button(side, "主角穿上", self.cloth_wear_player, width=10).pack(side="left", padx=8)
        tk.Label(side, text=f"当前金币：{self.p['gold']} G", font=FONT_B, bg=BG, fg=GOLD).pack(side="left", padx=14)

    def cloth_buy(self):
        sel = self.cloth_tree.selection()
        if not sel: return
        cid = sel[0]; c = clothes_data[cid]
        if cid in self.p["owned_clothes"]:
            self.log(f"已拥有【{c['name']}】。"); return
        if self.p["gold"] < c["price"]:
            self.log(f"金币不足。"); return
        self.p["gold"] -= c["price"]; self.p["owned_clothes"].append(cid)
        self.log(f"购买了服装【{c['name']}】。")
        self.show_page("clothes")

    def cloth_wear_player(self):
        sel = self.cloth_tree.selection()
        if not sel: return
        cid = sel[0]
        if cid not in self.p["owned_clothes"]:
            self.log("你还没有这件服装。"); return
        self.p["wearing"]["player"] = cid
        self.log(f"你穿上了【{clothes_data[cid]['name']}】。")
        self.show_page("clothes")

    # ============================================================
    # 女主养成
    # ============================================================
    def page_heroine(self):
        tk.Label(self.content, text="女主养成", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16,2))
        tk.Label(self.content, text="对话/赠礼/约会/换装提升好感，满100可告白",
                 font=FONT_S, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18)
        row = tk.Frame(self.content, bg=BG); row.pack(fill="both", expand=True, padx=14, pady=10)
        for hid, h in heroine_def.items():
            aff = self.p["affection"].get(hid, 0)
            card = tk.Frame(row, bg=PANEL); card.pack(side="left", fill="both", expand=True, padx=5)
            tk.Label(card, text=h["name"], font=("Microsoft YaHei UI",13,"bold"),
                     bg=PANEL, fg=GOLD).pack(anchor="w", padx=12, pady=(10,0))
            tk.Label(card, text=f"{h['race']} · {h['role']}", font=FONT_S,
                     bg=PANEL, fg=FG_DIM).pack(anchor="w", padx=12)
            bar = StatBar(card, 210, 16, "#e0568a"); bar.pack(padx=12, pady=6, anchor="w")
            bar.set(aff/100.0, f"好感 {aff} / 100")
            tk.Label(card, text=f"关系：{affection_stage(hid, aff)}",
                     font=FONT_S, bg=PANEL, fg=FG).pack(anchor="w", padx=12)
            worn = self.p["wearing"].get(hid)
            tk.Label(card, text=f"服装：{clothes_data[worn]['name'] if worn else '无'}",
                     font=FONT_S, bg=PANEL, fg=FG_DIM).pack(anchor="w", padx=12)
            tk.Label(card, text=f"羁绊：{h['buff_desc']}", font=FONT_S, bg=PANEL, fg=OK_COLOR,
                     wraplength=px(220), justify="left").pack(anchor="w", padx=12, pady=(4,8))
            b1 = tk.Frame(card, bg=PANEL); b1.pack(fill="x", padx=10, pady=(0,4))
            make_button(b1, "对话", lambda x=hid: self.heroine_talk(x), width=6, font=FONT_S).pack(side="left", padx=2)
            make_button(b1, "送礼", lambda x=hid: self.heroine_gift(x), width=6, font=FONT_S).pack(side="left", padx=2)
            make_button(b1, "约会", lambda x=hid: self.heroine_date(x), width=6, font=FONT_S).pack(side="left", padx=2)
            b2 = tk.Frame(card, bg=PANEL); b2.pack(fill="x", padx=10, pady=(0,12))
            make_button(b2, "换装", lambda x=hid: self.heroine_dress(x), width=6, font=FONT_S).pack(side="left", padx=2)
            make_button(b2, "告白", lambda x=hid: self.heroine_confess(x), accent=True,
                        width=6, font=FONT_S).pack(side="left", padx=2)

    def heroine_talk(self, hid):
        h = heroine_def[hid]; aff = self.p["affection"].get(hid, 0)
        pool = h["dialog_low"] if aff < 30 else (h["dialog_mid"] if aff < 60 else h["dialog_high"])
        self.log(f"{h['name']}：{random.choice(pool)}")
        self.p["affection"][hid] = aff + 3
        self.log(f"{h['name']}好感度 +3，当前 {self.p['affection'][hid]}。")
        self.show_page("heroine")

    def heroine_gift(self, hid):
        h = heroine_def[hid]
        gifts = [(i, it) for i, it in enumerate(self.p["inventory"]) if it.get("type") == "gift"]
        if not gifts:
            self.log("背包里没有礼物。"); messagebox.showinfo("赠礼","背包里没有礼物。",parent=self); return
        opts = [(f"{it['name']}  好感+{it.get('affection',0)}" +
                 (" (最喜欢)" if it.get("key") == h["fav_gift"] else ""), i) for i, it in gifts]
        idx = self.ask_choice(f"赠送礼物给 {h['name']}", opts)
        if idx is None or idx >= len(self.p["inventory"]): return
        it = self.p["inventory"][idx]
        val = it.get("affection", 0)
        if it.get("key") == h["fav_gift"]:
            val = int(val * 1.5)
            self.log(f"这是{h['name']}最喜欢的礼物！")
        self.p["inventory"].pop(idx)
        self.p["affection"][hid] += val
        self.log(f"送出【{it['name']}】，{h['name']}好感度 +{val}，当前 {self.p['affection'][hid]}。")
        self.show_page("heroine")

    def heroine_date(self, hid):
        h = heroine_def[hid]
        opts = [("森林散步   免费         好感 +5", (0,5)),
                ("湖畔赏景   50金币       好感 +10", (50,10)),
                ("豪华晚餐   150金币      好感 +18", (150,18)),
                ("星空赏月   200金币      好感 +25", (200,25))]
        pick = self.ask_choice(f"与 {h['name']} 约会", opts)
        if pick is None: return
        cost, val = pick
        if self.p["gold"] < cost:
            self.log("金币不足。"); return
        self.p["gold"] -= cost; self.p["affection"][hid] += val
        self.log(f"你们一起度过了愉快的时光。{random.choice(h['date_events'])}")
        self.log(f"{h['name']}好感度 +{val}，当前 {self.p['affection'][hid]}。")
        self.show_page("heroine")

    def heroine_dress(self, hid):
        h = heroine_def[hid]
        if not self.p["owned_clothes"]:
            self.log("还没有任何服装。"); messagebox.showinfo("换装","请先到服装店购买。",parent=self); return
        REMOVE = "__remove__"
        opts = [(clothes_data[cid]["name"], cid) for cid in self.p["owned_clothes"]]
        opts.append(("（脱下当前服装）", REMOVE))
        cid = self.ask_choice(f"为 {h['name']} 换装", opts)
        if cid is None: return
        if cid == REMOVE:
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
            self.log(f"你和{h['name']}已经是恋人了。"); return
        aff = self.p["affection"].get(hid, 0)
        if aff < 100:
            self.log(f"{h['name']}好感度不足（需要100，当前{aff}）。"); return
        if not messagebox.askyesno("告白", f"确定向{h['name']}告白？", parent=self): return
        self.p["heroine_confess"][hid] = True
        self.log(f"你鼓起勇气向{h['name']}告白……")
        self.log(f"{h['name']}：{h['confess_line']}")
        self.log("她接受了你的告白！")
        messagebox.showinfo("告白成功", f"{h['name']}接受了你的告白！", parent=self)
        self.show_page("heroine")

    # ============================================================
    # 伙伴管理
    # ============================================================
    def page_companion(self):
        tk.Label(self.content, text="伙伴管理", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16,2))
        tk.Label(self.content, text="接招募任务，完成后伙伴入队；可装备武器防具",
                 font=FONT_S, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18)
        wrap = tk.Frame(self.content, bg=BG); wrap.pack(fill="both", expand=True, padx=14, pady=10)
        self.comp_tree = make_tree(wrap, ("名字","种族/职业","等级","状态","HP","好感"),
                                    (90,150,60,110,110,60), height=13)
        self.comp_tree.pack(side="left", fill="both", expand=True)
        sb = ttk.Scrollbar(wrap, command=self.comp_tree.yview); sb.pack(side="left", fill="y")
        self.comp_tree.configure(yscrollcommand=sb.set)
        for cid, c in self.p["companions"].items():
            in_team = cid in self.p["team"]
            state = "随行中" if in_team else ("已招募(待命)" if c.get("recruited") else "未招募")
            cmax, _, _ = calc_companion_stats(cid)
            self.comp_tree.insert("", "end", iid=cid,
                                  values=(c["name"], f"{c['race']}·{c['role']}",
                                          f"Lv.{c.get('level',1)}", state,
                                          f"{c['current_hp']}/{cmax}", c["affection"]))
        self.comp_tree.selection_set(next(iter(self.p["companions"])))
        side = tk.Frame(self.content, bg=BG); side.pack(fill="x", padx=14, pady=(0,12))
        make_button(side, "接招募任务", self.comp_recruit, width=11).pack(side="left")
        make_button(side, "入队", self.comp_join, accent=True, width=7).pack(side="left", padx=6)
        make_button(side, "离队", self.comp_leave, width=7).pack(side="left")
        make_button(side, "装备武器", lambda: self.comp_equip("weapon"), width=9).pack(side="left", padx=6)
        make_button(side, "装备防具", lambda: self.comp_equip("armor"), width=9).pack(side="left")
        make_button(side, "卸下装备", self.comp_unequip, width=9).pack(side="left", padx=6)

    def _comp_selected(self):
        sel = self.comp_tree.selection()
        if not sel:
            messagebox.showinfo("提示","请先选择一位伙伴。",parent=self); return None
        return sel[0]

    def comp_recruit(self):
        cid = self._comp_selected()
        if cid is None: return
        c = self.p["companions"][cid]
        if c.get("recruited"):
            self.log(f"{c['name']}已经加入队伍了。"); return
        qid = c["recruit_quest"]
        for q in self.p["quest_list"]:
            if q["id"] == qid:
                self.log(f"已接取招募{c['name']}的任务。"); return
        self.p["quest_list"].append({"id": qid, "desc": f"招募{c['name']}，完成【{qid}】",
                                     "progress": 0, "target": 1, "complete": False})
        self.log(f"接取招募支线：{qid}。")
        self.show_page("companion")

    def comp_join(self):
        cid = self._comp_selected()
        if cid is None: return
        c = self.p["companions"][cid]
        if not c.get("recruited"):
            self.log(f"{c['name']}尚未加入。"); return
        if cid in self.p["team"]:
            self.log(f"{c['name']}已经在队伍中了。"); return
        self.p["team"].append(cid)
        self.log(f"{c['name']}加入了队伍！")
        self.show_page("companion")

    def comp_leave(self):
        cid = self._comp_selected()
        if cid is None: return
        c = self.p["companions"][cid]
        if cid in self.p["team"]:
            self.p["team"].remove(cid)
            self.log(f"{c['name']}回到营地待命。")
        else:
            self.log(f"{c['name']}不在队伍中。")
        self.show_page("companion")

    def comp_equip(self, slot):
        cid = self._comp_selected()
        if cid is None: return
        c = self.p["companions"][cid]
        label = "武器" if slot == "weapon" else "防具"
        cands = [(i, it) for i, it in enumerate(self.p["inventory"]) if it.get("type") == slot]
        if not cands:
            self.log(f"背包中没有可装备的{label}。"); return
        opts = [(f"{it['name']}   {it.get('desc','')}", i) for i, it in cands]
        idx = self.ask_choice(f"为 {c['name']} 装备{label}", opts)
        if idx is None or idx >= len(self.p["inventory"]): return
        gear = self.p["inventory"][idx]
        old = c["equip"][slot]
        c["equip"][slot] = gear
        self.p["inventory"].pop(idx)
        if old: self.p["inventory"].append(old)
        self.log(f"{c['name']}装备了【{gear['name']}】。")
        self.show_page("companion")

    def comp_unequip(self):
        cid = self._comp_selected()
        if cid is None: return
        c = self.p["companions"][cid]
        removed = []
        for slot in ("weapon","armor"):
            if c["equip"][slot]:
                removed.append(c["equip"][slot]["name"])
                self.p["inventory"].append(c["equip"][slot]); c["equip"][slot] = None
        self.log(f"从{c['name']}身上卸下了：" + "、".join(removed) if removed else "没有装备。")
        self.show_page("companion")

    # ============================================================
    # NPC 互动
    # ============================================================
    def page_npc(self):
        sid = self.p["location"]
        tk.Label(self.content, text=f"NPC 互动 · {scene_data[sid]['name']}",
                 font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16,2))
        avail = [nid for nid, n in npc_data.items() if n.get("scene") == sid]
        if not avail:
            tk.Label(self.content, text="这里没有可以互动的 NPC。", font=FONT,
                     bg=BG, fg=FG_DIM).pack(anchor="w", padx=18, pady=20); return
        wrap = tk.Frame(self.content, bg=BG); wrap.pack(fill="both", expand=True, padx=14, pady=10)
        self.npc_tree = make_tree(wrap, ("名字","好感度","特殊交互"), (150,100,220), height=13)
        self.npc_tree.pack(side="left", fill="both", expand=True)
        sb = ttk.Scrollbar(wrap, command=self.npc_tree.yview); sb.pack(side="left", fill="y")
        self.npc_tree.configure(yscrollcommand=sb.set)
        action_cn = {"shop":"打开商店","unlock_ruin":"解锁古老遗迹","unlock_snow":"解锁雪原",
                     "unlock_harbor":"解锁港湾","unlock_graveyard":"解锁墓园","unlock_dragon":"解锁龙域",
                     "bless_heal":"治疗(一次性)","bless_mp":"恢复魔力(一次性)",
                     "bless_def":"防御永久+2(一次性)","bless_all":"龙之祝福(一次性)","heal_team":"全队治疗(一次性)"}
        for nid in avail:
            n = npc_data[nid]
            aff = self.p.get("npc_affection", {}).get(nid, 0)
            act = action_cn.get(n.get("action"), "—")
            if n.get("gift_item") and not self.p.get("npc_gift_got", {}).get(nid): act = "有赠礼"
            self.npc_tree.insert("", "end", iid=nid, values=(n["name"], aff, act))
        self.npc_tree.selection_set(avail[0])
        side = tk.Frame(self.content, bg=BG); side.pack(fill="x", padx=14, pady=(0,12))
        make_button(side, "与他/她交谈", self.npc_talk, accent=True, width=13).pack(side="left")

    def npc_talk(self):
        sel = self.npc_tree.selection()
        if not sel: return
        nid = sel[0]; n = npc_data[nid]; p = self.p
        if nid == "elder" and p["moonflower_done"]:
            dlg = n.get("dialog_after_moonflower", n["dialog"])
        elif nid == "hunter" and p["ruin_unlock"]:
            dlg = n.get("dialog_after_ruin", n["dialog"])
        elif nid == "merchant" and p["gold"] > 1000:
            dlg = n.get("dialog_rich", n["dialog"])
        else:
            dlg = n["dialog"]
        self.log(f"—— 与【{n['name']}】交谈 ——")
        for line in dlg: self.log(f"{n['name']}：{line}")
        p.setdefault("npc_affection", {})
        p["npc_affection"][nid] = p["npc_affection"].get(nid, 0) + 2
        self.log(f"{n['name']}对你的好感度 +2（当前 {p['npc_affection'][nid]}）。")
        if n.get("once"):
            p.setdefault("npc_gift_got", {})
            if n.get("gift_item"):
                gk = n["gift_item"]
                if gk in shop_item_data and not p["npc_gift_got"].get(nid):
                    p["inventory"].append(shop_item_data[gk].copy())
                    p["npc_gift_got"][nid] = True
                    self.log(f"{n['name']}赠送了你【{shop_item_data[gk]['name']}】！")
            if n.get("reward_gold") and not p["npc_gift_got"].get(nid+"_gold"):
                p["gold"] += n["reward_gold"]; p["npc_gift_got"][nid+"_gold"] = True
                self.log(f"获得 {n['reward_gold']} 金币！")
        act = n.get("action")
        if act == "shop":
            self.show_page("shop"); return
        if act in ("unlock_ruin","unlock_snow","unlock_harbor","unlock_graveyard","unlock_dragon"):
            flag = {"unlock_ruin":"ruin_unlock","unlock_snow":"snow_unlock","unlock_harbor":"harbor_unlock",
                    "unlock_graveyard":"graveyard_unlock","unlock_dragon":"dragon_unlock"}[act]
            if not p.get(flag):
                p[flag] = True
                nm = {"unlock_ruin":"古老遗迹","unlock_snow":"雪原","unlock_harbor":"港湾",
                      "unlock_graveyard":"墓园","unlock_dragon":"龙域"}[act]
                self.log(f"{n['name']}告诉了你方位，【{nm}】已解锁！")
        elif act in ("bless_heal","bless_mp","bless_def","bless_all","heal_team"):
            p.setdefault("npc_once", {})
            if p["npc_once"].get(nid):
                self.log(f"{n['name']}的帮助已经生效过了。")
            else:
                p["npc_once"][nid] = True
                atk, df, mx = calc_total_stats()
                if act == "bless_heal": p["hp"] = mx; self.log("生命完全恢复！")
                elif act == "bless_mp": p["mp"] = p["max_mp"]; self.log("魔力全部恢复！")
                elif act == "bless_def": p["base_defense"] += 2; self.log("防御力永久 +2！")
                elif act == "bless_all":
                    p["hp"] = mx; p["mp"] = p["max_mp"]; p["base_attack"] += 3
                    self.log("龙之祝福：HP/MP回满，攻击力永久 +3！")
                elif act == "heal_team":
                    p["hp"] = mx; p["mp"] = p["max_mp"]
                    for cid in p["companions"]:
                        comp = p["companions"][cid]
                        chp, _, _ = calc_companion_stats(cid)
                        comp["current_hp"] = chp; comp["current_mp"] = comp["base_mp"]
                    self.log("全队 HP/MP 恢复！")
        if nid == "elder" and not p["quest_moonflower"] and not p["moonflower_done"]:
            if messagebox.askyesno("支线任务","接受月光花支线任务吗？",parent=self):
                p["quest_moonflower"] = True
                self.log("接取支线任务【月光花净化泉水】！")
        self.show_page("npc")

    # ============================================================
    # 任务日志
    # ============================================================
    def page_quest(self):
        tk.Label(self.content, text="任务日志", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16,6))
        box = tk.Text(self.content, bg=PANEL, fg=FG, font=FONT, relief="flat",
                      wrap="word", padx=16, pady=12)
        box.pack(fill="both", expand=True, padx=14, pady=(0,14))
        p = self.p; lines = []
        lines.append("【主线任务】击败魔王，终结黑暗！")
        lines.append("    状态：" + ("已完成" if p.get("demon_defeated") else "进行中"))
        lines.append("")
        lines.append("【支线任务】")
        if p["quest_moonflower"]: lines.append(f"    月光花净化泉水：收集月光花 {p['moonflower_count']}/3")
        elif p["moonflower_done"]: lines.append("    月光花净化泉水：已完成")
        else: lines.append("    月光花净化泉水：未接取")
        lines.append("")
        lines.append("【女主养成进度】")
        for hid, h in heroine_def.items():
            aff = p["affection"].get(hid, 0)
            lines.append(f"    {h['name']}：好感 {aff}/100    关系：{affection_stage(hid, aff)}")
        lines.append("")
        lines.append("【伙伴招募任务】")
        pending = [(cid, c) for cid, c in p["companions"].items() if not c.get("recruited")]
        if pending:
            for cid, c in pending: lines.append(f"    {c['name']}：招募任务【{c['recruit_quest']}】待完成")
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

    # ============================================================
    # 营地 / 状态 / 存档
    # ============================================================
    def page_camp(self):
        tk.Label(self.content, text="营地休息", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16,4))
        tk.Label(self.content, text="在营地休整，恢复主角与所有伙伴的 HP/MP",
                 font=FONT, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18, pady=(0,14))
        make_button(self.content, "开始休息", self.do_camp, accent=True, width=14,
                    font=("Microsoft YaHei UI",11,"bold")).pack(anchor="w", padx=18)

    def do_camp(self):
        p = self.p
        atk, df, mx = calc_total_stats()
        p["hp"] = mx; p["mp"] = p["max_mp"]
        for cid in p["companions"]:
            c = p["companions"][cid]
            chp, _, _ = calc_companion_stats(cid)
            c["current_hp"] = chp; c["current_mp"] = c["base_mp"]
        self.log("全队 HP/MP 完全恢复！")
        self.show_page("camp")

    def page_status(self):
        tk.Label(self.content, text="角色状态", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16,6))
        box = tk.Text(self.content, bg=PANEL, fg=FG, font=FONT, relief="flat",
                      wrap="word", padx=16, pady=12)
        box.pack(fill="both", expand=True, padx=14, pady=(0,14))
        p = self.p; atk, df, mx = calc_total_stats()
        lines = [f"【主角】{p['name']}    Lv.{p.get('level',1)}",
                 f"    经验：{p.get('exp',0)} / {p.get('next_exp',100)}",
                 f"    HP：{p['hp']}/{mx}      MP：{p['mp']}/{p['max_mp']}",
                 f"    攻击：{atk}      防御：{df}",
                 f"    金币：{p['gold']}",
                 f"    武器：{p['equip']['weapon']['name'] if p['equip']['weapon'] else '无'}    防具：{p['equip']['armor']['name'] if p['equip']['armor'] else '无'}",
                 ""]
        lines.append("【女主羁绊】")
        for hid, h in heroine_def.items():
            aff = p["affection"].get(hid, 0)
            lines.append(f"    {h['name']}（{h['role']}）好感 {aff}    关系：{affection_stage(hid, aff)}")
        lines.append("")
        lines.append("【伙伴队伍】")
        if not p["team"]: lines.append("    暂无伙伴同行。")
        for cid in p["team"]:
            c = p["companions"][cid]
            cmax, catk, cdef = calc_companion_stats(cid)
            lines.append(f"    {c['name']} Lv.{c.get('level',1)}    HP {c['current_hp']}/{cmax}    MP {c['current_mp']}/{c['base_mp']}")
            lines.append(f"        攻击 {catk}    防御 {cdef}    好感 {c['affection']}")
        box.insert("1.0", "\n".join(lines))
        box.configure(state="disabled")

    def page_save(self):
        tk.Label(self.content, text="存档 / 读档", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(16,4))
        tk.Label(self.content, text="存档会写入游戏目录下的 save.json",
                 font=FONT, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18, pady=(0,14))
        row = tk.Frame(self.content, bg=BG); row.pack(anchor="w", padx=18)
        make_button(row, "保存游戏", self.do_save, accent=True, width=12).pack(side="left")
        make_button(row, "读取存档", self.do_load, width=12).pack(side="left", padx=8)
        make_button(row, "重新开始", self.do_restart, danger=True, width=12).pack(side="left")

    def do_restart(self):
        if not messagebox.askyesno("重新开始","确定放弃当前进度？",parent=self): return
        name = simpledialog.askstring("新的冒险","请输入冒险者名字：",
                                       initialvalue=self.p["name"] or "冒险者", parent=self)
        if not name: return
        self._new_game(name)
        self.show_page("explore")
        self.log(f"新的冒险开始了！冒险者：{name}")

    # ============================================================
    # 内置修改器（增强版）
    # ============================================================
    def page_cheat(self):
        tk.Label(self.content, text="内置修改器", font=FONT_T, bg=BG, fg=GOLD).pack(anchor="w", padx=18, pady=(14,2))
        tk.Label(self.content, text="修改属性 / 搜索添加物品 / 调整好感度 / 解锁场景",
                 font=FONT_S, bg=BG, fg=FG_DIM).pack(anchor="w", padx=18, pady=(0,6))
        nb = ttk.Notebook(self.content); nb.pack(fill="both", expand=True, padx=14, pady=(0,12))
        self._cheat_tab_stats(nb)
        self._cheat_tab_items(nb)
        self._cheat_tab_clothes(nb)
        self._cheat_tab_affection(nb)
        self._cheat_tab_misc(nb)

    # ---- ① 角色属性 ----
    def _cheat_tab_stats(self, nb):
        p = self.p
        tab = tk.Frame(nb, bg=PANEL); nb.add(tab, text="角色属性")
        grid = tk.Frame(tab, bg=PANEL); grid.pack(fill="x", padx=16, pady=(14,6))
        fields = [("等级","level",p.get("level",1)),("经验 exp","exp",p.get("exp",0)),
                  ("升级所需经验","next_exp",p.get("next_exp",100)),
                  ("当前 HP","hp",p["hp"]),("最大 HP","max_hp",p["max_hp"]),
                  ("当前 MP","mp",p["mp"]),("最大 MP","max_mp",p["max_mp"]),
                  ("基础攻击","base_attack",p["base_attack"]),
                  ("基础防御","base_defense",p["base_defense"]),("金币","gold",p["gold"])]
        self.stat_vars = {}
        for i, (label, key, val) in enumerate(fields):
            r, c = divmod(i, 2)
            cell = tk.Frame(grid, bg=PANEL); cell.grid(row=r, column=c, sticky="w", padx=8, pady=5)
            tk.Label(cell, text=label, font=FONT_S, bg=PANEL, fg=FG, width=12, anchor="w").pack(side="left")
            v = tk.StringVar(value=str(val)); self.stat_vars[key] = v
            tk.Entry(cell, textvariable=v, font=FONT_S, bg=PANEL2, fg=FG,
                     insertbackground=FG, relief="flat", width=12, justify="center"
                     ).pack(side="left", ipady=3, padx=(4,0))
        row = tk.Frame(tab, bg=PANEL); row.pack(fill="x", padx=16, pady=(4,14))
        make_button(row, "应用修改", self.cheat_apply_stats, accent=True, width=12).pack(side="left")
        make_button(row, "全属性拉满", self.cheat_max_stats, width=12).pack(side="left", padx=8)
        make_button(row, "重置经验条", self.cheat_reset_exp, width=12).pack(side="left")

    def cheat_apply_stats(self):
        p = self.p; changed = []
        for key, var in self.stat_vars.items():
            try: val = int(float(var.get().strip()))
            except (TypeError, ValueError):
                self.log(f"修改器：字段【{key}】输入无效，已跳过。"); continue
            if key in ("max_hp","max_mp","level"): val = max(1, val)
            elif key in ("exp","next_exp","gold","base_attack","base_defense"): val = max(0, val)
            p[key] = val; changed.append(key)
        p["hp"] = max(0, min(p["hp"], p["max_hp"]))
        p["mp"] = max(0, min(p["mp"], p["max_mp"]))
        self.log("修改器：属性已应用 → " + "、".join(changed))
        self.show_page("cheat")

    def cheat_max_stats(self):
        p = self.p
        p["level"] = 99; p["max_hp"] = 9999; p["hp"] = 9999
        p["max_mp"] = 9999; p["mp"] = 9999
        p["base_attack"] = 999; p["base_defense"] = 999; p["gold"] = 999999
        self.log("修改器：全属性拉满（Lv.99 / HP·MP 9999 / 攻防 999 / 金币 999999）！")
        self.show_page("cheat")

    def cheat_reset_exp(self):
        self.p["exp"] = 0; self.p["next_exp"] = 100
        self.log("修改器：经验条已重置为 0 / 100。")
        self.show_page("cheat")

    # ---- ② 物品 / 装备 ----
    def _cheat_tab_items(self, nb):
        tab = tk.Frame(nb, bg=PANEL); nb.add(tab, text="物品 / 装备")
        top = tk.Frame(tab, bg=PANEL); top.pack(fill="x", padx=14, pady=(12,6))
        tk.Label(top, text="搜索：", font=FONT_S, bg=PANEL, fg=FG).pack(side="left")
        self.cheat_search_var = tk.StringVar()
        ent = tk.Entry(top, textvariable=self.cheat_search_var, font=FONT_S,
                       bg=PANEL2, fg=FG, insertbackground=FG, relief="flat", width=20)
        ent.pack(side="left", padx=6, ipady=3)
        ent.bind("<KeyRelease>", lambda e: self._cheat_fill_items())
        make_button(top, "清空", lambda: (self.cheat_search_var.set(""), self._cheat_fill_items()),
                    width=6, font=FONT_S).pack(side="left")
        make_button(top, "全部装备", self.cheat_add_all_gear, width=9, font=FONT_S).pack(side="left", padx=6)
        make_button(top, "全部礼物", self.cheat_add_all_gifts, width=9, font=FONT_S).pack(side="left")
        make_button(top, "全部消耗品", self.cheat_add_all_consume, width=10, font=FONT_S).pack(side="left", padx=6)
        wrap = tk.Frame(tab, bg=PANEL); wrap.pack(fill="both", expand=True, padx=14, pady=(0,6))
        self.cheat_item_tree = make_tree(wrap, ("名称","类型","说明","价格"), (180,80,300,80), height=10)
        self.cheat_item_tree.pack(side="left", fill="both", expand=True)
        sb = ttk.Scrollbar(wrap, command=self.cheat_item_tree.yview); sb.pack(side="left", fill="y")
        self.cheat_item_tree.configure(yscrollcommand=sb.set)
        self.cheat_item_tree.bind("<Double-1>", lambda e: self.cheat_add_item())
        bottom = tk.Frame(tab, bg=PANEL); bottom.pack(fill="x", padx=14, pady=(0,12))
        make_button(bottom, "添加到背包", self.cheat_add_item, accent=True, width=12).pack(side="left")
        tk.Label(bottom, text="（Ctrl多选 / 双击行添加）", font=FONT_S, bg=PANEL, fg=FG_DIM).pack(side="left", padx=10)
        self._cheat_fill_items()

    def _cheat_fill_items(self):
        if not hasattr(self, "cheat_item_tree"): return
        tree = self.cheat_item_tree
        try: tree.delete(*tree.get_children())
        except Exception: return
        kw = self.cheat_search_var.get().strip().lower()
        type_cn = {"consume":"消耗品","weapon":"武器","armor":"防具","gift":"礼物","material":"材料"}
        for key, it in shop_item_data.items():
            if kw and kw not in key.lower() \
               and kw not in it.get("name","").lower() \
               and kw not in it.get("desc","").lower() \
               and kw not in type_cn.get(it.get("type"),"").lower(): continue
            tree.insert("", "end", iid=key,
                        values=(it["name"], type_cn.get(it.get("type"),"其他"),
                                it.get("desc",""), f"{it['price']} G"))

    def cheat_add_item(self):
        tree = getattr(self, "cheat_item_tree", None)
        if tree is None: return
        sel = tree.selection()
        if not sel:
            self.log("修改器：请先在列表里选择物品。"); return
        names = []
        for key in sel:
            if key in shop_item_data:
                self.p["inventory"].append(shop_item_data[key].copy())
                names.append(shop_item_data[key]["name"])
        if names: self.log("修改器：已添加 " + "、".join(names) + " 到背包。")

    def cheat_add_all_gear(self):
        n = 0
        for it in shop_item_data.values():
            if it.get("type") in ("weapon","armor"):
                self.p["inventory"].append(it.copy()); n += 1
        self.log(f"修改器：已添加全部武器与防具（{n} 件）。")

    def cheat_add_all_gifts(self):
        n = 0
        for it in shop_item_data.values():
            if it.get("type") == "gift":
                self.p["inventory"].append(it.copy()); n += 1
        self.log(f"修改器：已添加全部礼物（{n} 件）。")

    def cheat_add_all_consume(self):
        n = 0
        for it in shop_item_data.values():
            if it.get("type") == "consume":
                self.p["inventory"].append(it.copy()); n += 1
        self.log(f"修改器：已添加全部消耗品（{n} 件）。")

    # ---- ③ 服装 ----
    def _cheat_tab_clothes(self, nb):
        tab = tk.Frame(nb, bg=PANEL); nb.add(tab, text="服装")
        wrap = tk.Frame(tab, bg=PANEL); wrap.pack(fill="both", expand=True, padx=14, pady=(12,6))
        self.cheat_cloth_tree = make_tree(wrap, ("名称","属性加成","价格","状态"),
                                           (170,160,90,110), height=11)
        self.cheat_cloth_tree.pack(side="left", fill="both", expand=True)
        sb = ttk.Scrollbar(wrap, command=self.cheat_cloth_tree.yview); sb.pack(side="left", fill="y")
        self.cheat_cloth_tree.configure(yscrollcommand=sb.set)
        self.cheat_cloth_tree.bind("<Double-1>", lambda e: self.cheat_add_cloth())
        for cid, c in clothes_data.items():
            b = c.get("bonus", {})
            bstr = "  ".join(f"{k}+{v}" for k,v in b.items()) if b else "无加成"
            owned = "已拥有" if cid in self.p["owned_clothes"] else "未拥有"
            self.cheat_cloth_tree.insert("", "end", iid=cid,
                                          values=(c["name"], bstr, f"{c['price']} G", owned))
        bottom = tk.Frame(tab, bg=PANEL); bottom.pack(fill="x", padx=14, pady=(0,12))
        make_button(bottom, "添加到服装库", self.cheat_add_cloth, accent=True, width=13).pack(side="left")
        make_button(bottom, "添加全部服装", self.cheat_add_all_clothes, width=12).pack(side="left", padx=8)
        tk.Label(bottom, text="（双击行也可添加）", font=FONT_S, bg=PANEL, fg=FG_DIM).pack(side="left", padx=6)

    def cheat_add_cloth(self):
        tree = getattr(self, "cheat_cloth_tree", None)
        if tree is None: return
        sel = tree.selection()
        if not sel:
            self.log("修改器：请先选择一件服装。"); return
        names = []
        for cid in sel:
            if cid in clothes_data and cid not in self.p["owned_clothes"]:
                self.p["owned_clothes"].append(cid)
                names.append(clothes_data[cid]["name"])
        if names:
            self.log("修改器：已添加服装 " + "、".join(names) + "。")
            self.show_page("cheat")
        else:
            self.log("修改器：选中的服装已全部拥有。")

    def cheat_add_all_clothes(self):
        n = 0
        for cid in clothes_data:
            if cid not in self.p["owned_clothes"]:
                self.p["owned_clothes"].append(cid); n += 1
        self.log(f"修改器：已添加全部服装（新增 {n} 件，共 {len(self.p['owned_clothes'])} 件）。")
        self.show_page("cheat")

    # ---- ④ 好感度 ----
    def _cheat_tab_affection(self, nb):
        tab = tk.Frame(nb, bg=PANEL); nb.add(tab, text="好感度")
        self.aff_amount = tk.StringVar(value="100")

        def section(title, options, kind):
            box = tk.LabelFrame(tab, text=" " + title + " ", font=FONT_B,
                                bg=PANEL, fg=GOLD, bd=1, relief="groove")
            box.pack(fill="x", padx=16, pady=8, ipady=4)
            if not options:
                tk.Label(box, text="（暂无可选对象）", font=FONT_S, bg=PANEL, fg=FG_DIM).pack(anchor="w", padx=10, pady=6)
                return
            row = tk.Frame(box, bg=PANEL); row.pack(fill="x", padx=10, pady=6)
            tk.Label(row, text="对象：", font=FONT_S, bg=PANEL, fg=FG).pack(side="left")
            cb = ttk.Combobox(row, values=[o[0] for o in options], state="readonly",
                              width=16, font=FONT_S)
            cb.current(0); cb.pack(side="left", padx=4)
            def cur_key():
                i = cb.current()
                return options[i][1] if 0 <= i < len(options) else None
            tk.Label(row, text="数值：", font=FONT_S, bg=PANEL, fg=FG).pack(side="left", padx=(14,0))
            tk.Entry(row, textvariable=self.aff_amount, font=FONT_S, bg=PANEL2,
                     fg=FG, insertbackground=FG, relief="flat", width=8, justify="center"
                     ).pack(side="left", padx=4, ipady=3)
            make_button(row, "增加",
                        lambda: self.cheat_aff_add(kind, cur_key(), self.aff_amount.get(), 1),
                        accent=True, width=6, font=FONT_S).pack(side="left", padx=6)
            make_button(row, "减少",
                        lambda: self.cheat_aff_add(kind, cur_key(), self.aff_amount.get(), -1),
                        width=6, font=FONT_S).pack(side="left")
            make_button(row, "设为 100",
                        lambda: self.cheat_aff_set(kind, cur_key(), 100),
                        width=9, font=FONT_S).pack(side="left", padx=6)
            make_button(row, "清零",
                        lambda: self.cheat_aff_set(kind, cur_key(), 0),
                        danger=True, width=6, font=FONT_S).pack(side="left")

        comp_opts = [(c["name"], cid) for cid, c in self.p["companions"].items()]
        heroine_opts = [(h["name"], hid) for hid, h in heroine_def.items()]
        npc_opts = [(n["name"], nid) for nid, n in npc_data.items()]
        section("伙伴好感度", comp_opts, "comp")
        section("女主好感度", heroine_opts, "heroine")
        section("NPC 好感度", npc_opts, "npc")

    def cheat_aff_add(self, kind, key, amount_str, sign=1):
        if key is None: return
        try: val = int(float(amount_str)) * sign
        except (TypeError, ValueError):
            self.log("修改器：好感度数值无效。"); return
        self._cheat_apply_aff(kind, key, val, "add")

    def cheat_aff_set(self, kind, key, value):
        if key is None: return
        self._cheat_apply_aff(kind, key, int(value), "set")

    def _cheat_apply_aff(self, kind, key, val, mode="add"):
        p = self.p
        if kind == "comp":
            c = p["companions"].get(key)
            if not c: return
            old = c.get("affection", 0)
            c["affection"] = max(0, val if mode == "set" else old + val)
            self.log(f"修改器：{c['name']} 好感度 {old} → {c['affection']}。")
        elif kind == "heroine":
            if key not in heroine_def: return
            old = p["affection"].get(key, 0)
            p["affection"][key] = max(0, val if mode == "set" else old + val)
            self.log(f"修改器：{heroine_def[key]['name']} 好感度 {old} → {p['affection'][key]}。")
        elif kind == "npc":
            if key not in npc_data: return
            p.setdefault("npc_affection", {})
            old = p["npc_affection"].get(key, 0)
            p["npc_affection"][key] = max(0, val if mode == "set" else old + val)
            self.log(f"修改器：{npc_data[key]['name']} 好感度 {old} → {p['npc_affection'][key]}。")

    # ---- ⑤ 场景 / 队伍 ----
    def _cheat_tab_misc(self, nb):
        tab = tk.Frame(nb, bg=PANEL); nb.add(tab, text="场景 / 队伍")
        box = tk.Frame(tab, bg=PANEL); box.pack(fill="x", padx=16, pady=14)
        make_button(box, "解锁全部场景", self.cheat_unlock_all, accent=True, width=18).pack(anchor="w", pady=4)
        make_button(box, "所有伙伴立即加入队伍", self.cheat_all_companions, width=22).pack(anchor="w", pady=4)
        make_button(box, "全队回满 HP / MP", self.cheat_full_heal, width=22).pack(anchor="w", pady=4)
        make_button(box, "获得古老钥匙 + 铁矿石", self.cheat_quest_items, width=22).pack(anchor="w", pady=4)
        make_button(box, "所有招募任务标记完成", self.cheat_recruit_all, width=22).pack(anchor="w", pady=4)

    def cheat_unlock_all(self):
        p = self.p
        for k in ("cave_unlock","ruin_unlock","snow_unlock","harbor_unlock",
                  "graveyard_unlock","dragon_unlock","village_unlock"):
            p[k] = True
        self.log("修改器：所有场景已解锁！")

    def cheat_all_companions(self):
        p = self.p
        for cid, comp in p["companions"].items():
            comp["recruited"] = True
            if cid not in p["team"]: p["team"].append(cid)
        self.log(f"修改器：全部伙伴已加入队伍（共 {len(p['team'])} 人）。")

    def cheat_full_heal(self):
        p = self.p
        _, _, mx = calc_total_stats()
        p["hp"] = mx; p["mp"] = p["max_mp"]
        for cid in p["companions"]:
            comp = p["companions"][cid]
            chp, _, _ = calc_companion_stats(cid)
            comp["current_hp"] = chp; comp["current_mp"] = comp["base_mp"]
        self.log("修改器：全队 HP/MP 已回满。")

    def cheat_quest_items(self):
        p = self.p
        p["has_key"] = True; p["cave_unlock"] = True; p["have_iron_ore"] = True
        if not any(it.get("name") == "古老钥匙" for it in p["inventory"]):
            p["inventory"].append({"name":"古老钥匙","desc":"洞穴大门钥匙","type":"quest"})
        if not any(it.get("name") == "优质铁矿石" for it in p["inventory"]):
            p["inventory"].append({"name":"优质铁矿石","desc":"托伦任务需要的矿石","type":"quest"})
        self.log("修改器：已获得古老钥匙与优质铁矿石，洞穴已解锁。")

    def cheat_recruit_all(self):
        p = self.p
        for q in p["quest_list"]:
            q["complete"] = True; q["progress"] = q["target"]
        for cid, comp in p["companions"].items():
            comp["recruited"] = True
        self.log("修改器：所有招募任务已标记为完成。")

    # ============================================================
    # 战斗系统
    # ============================================================
    def start_battle(self, monster_id):
        m = monsters[monster_id]
        self.bt = {"mid": monster_id, "name": m["name"], "hp": m["hp"], "maxhp": m["hp"],
                   "attack": m["attack"], "participated": [], "defending": False, "over": False}
        self.log(f"遭遇怪物：{m['name']}！进入战斗！")
        self.show_page("battle")

    def page_battle(self):
        bt = self.bt
        if not bt:
            self.show_page("explore"); return
        foe = tk.Frame(self.content, bg=PANEL); foe.pack(fill="x", padx=14, pady=(14,6))
        tk.Label(foe, text=bt["name"], font=("Microsoft YaHei UI",16,"bold"),
                 bg=PANEL, fg=DANGER).pack(anchor="w", padx=16, pady=(10,0))
        fb = StatBar(foe, 520, 20, DANGER); fb.pack(anchor="w", padx=16, pady=(4,12))
        fb.set(bt["hp"]/max(1,bt["maxhp"]), f"{max(0,bt['hp'])} / {bt['maxhp']}")
        tk.Label(foe, text=f"攻击力 {bt['attack']}", font=FONT_S, bg=PANEL, fg=FG_DIM).pack(anchor="w", padx=16, pady=(0,10))
        mine = tk.Frame(self.content, bg=PANEL); mine.pack(fill="x", padx=14, pady=6)
        atk, df, mx = calc_total_stats()
        tk.Label(mine, text=f"{self.p['name']}  Lv.{self.p.get('level',1)}", font=FONT_B,
                 bg=PANEL, fg=GOLD).pack(anchor="w", padx=16, pady=(10,0))
        pb = StatBar(mine, 520, 16, HP_COLOR); pb.pack(anchor="w", padx=16, pady=3)
        pb.set(self.p["hp"]/max(1,mx), f"HP  {self.p['hp']} / {mx}")
        mb = StatBar(mine, 520, 16, MP_COLOR); mb.pack(anchor="w", padx=16, pady=(0,8))
        mb.set(self.p["mp"]/max(1,self.p["max_mp"]), f"MP  {self.p['mp']} / {self.p['max_mp']}")
        for cid in self.p["team"]:
            c = self.p["companions"][cid]
            cmax, catk, cdef = calc_companion_stats(cid)
            r = tk.Frame(mine, bg=PANEL); r.pack(fill="x", padx=16, pady=2)
            dead = "（倒地）" if c["current_hp"] <= 0 else ""
            tk.Label(r, text=f"◆ {c['name']}{dead}", font=FONT_S, bg=PANEL,
                     fg=FG, width=14, anchor="w").pack(side="left")
            cb = StatBar(r, 300, 12, HP_COLOR); cb.pack(side="left")
            cb.set(c["current_hp"]/max(1,cmax), f"{max(0,c['current_hp'])}/{cmax}")
            tk.Label(r, text=f"  MP {c['current_mp']}/{c['base_mp']}", font=FONT_S,
                     bg=PANEL, fg=FG_DIM).pack(side="left")
        tk.Frame(mine, bg=PANEL, height=10).pack()
        acts = tk.Frame(self.content, bg=BG); acts.pack(fill="x", padx=14, pady=(10,4))
        disabled = bt["over"]
        def mk(text, cmd, accent=False):
            b = make_button(acts, text, cmd, accent=accent, width=11)
            if disabled: b.configure(state="disabled", bg=PANEL3, fg=FG_DIM)
            b.pack(side="left", padx=4, pady=3)
        mk("普通攻击", self.bt_attack, accent=True)
        mk("主角技能", self.bt_skill)
        mk("伙伴技能", self.bt_companion_skill)
        mk("全队进攻", self.bt_team_attack)
        mk("使用道具", self.bt_use_item)
        mk("防御", self.bt_defend)
        mk("逃跑", self.bt_flee)

    def _bt_victory(self):
        bt = self.bt
        bt["over"] = True
        m = monsters[bt["mid"]]
        self.p["gold"] += m["reward_gold"]
        self.log(f"你击败了{m['name']}！获得 {m['reward_gold']} 金币！")
        exp = m.get("exp", max(5, m["hp"]//3))
        self.p["exp"] += exp
        self.log(f"获得经验 {exp} 点。")
        while self.p["exp"] >= self.p["next_exp"]:
            self.p["exp"] -= self.p["next_exp"]
            self.p["level"] += 1
            self.p["max_hp"] += 15; self.p["max_mp"] += 8
            self.p["base_attack"] += 3; self.p["base_defense"] += 2
            self.p["hp"] = self.p["max_hp"]; self.p["mp"] = self.p["max_mp"]
            self.p["next_exp"] = int(self.p["next_exp"] * 1.5)
            self.log(f"升级！Lv.{self.p['level']}，HP/MP 回满！")
        for cid in self.p["team"]:
            c = self.p["companions"][cid]
            c["exp"] = c.get("exp",0) + max(3, exp//2)
            need = 50 * c.get("level", 1)
            while c["exp"] >= need:
                c["exp"] -= need; c["level"] = c.get("level",1) + 1
                c["base_hp"] += 8; c["base_atk"] += 2; c["base_def"] += 1; c["base_mp"] += 5
                c["current_hp"] = c["base_hp"]; c["current_mp"] = c["base_mp"]
                need = 50 * c["level"]
                self.log(f"{c['name']}升级到 Lv.{c['level']}！")
        key = random.choice(m["drop_table"])
        if key:
            self.p["inventory"].append(shop_item_data[key].copy())
            self.log(f"怪物掉落：【{shop_item_data[key]['name']}】！")
        for cid in bt["participated"]:
            self.p["companions"][cid]["affection"] += 3
        if bt["mid"] == "demon":
            self.p["demon_defeated"] = True
            self.p["game_over"] = True
            self._game_over_screen(victory=True)
            return
        # 招募任务检查
        for q in self.p["quest_list"]:
            if q["complete"]: continue
            for cid, comp in self.p["companions"].items():
                if comp["recruit_quest"] == q["id"] and q["progress"] >= q["target"]:
                    q["complete"] = True; comp["recruited"] = True
                    if cid not in self.p["team"]: self.p["team"].append(cid)
                    self.log(f"任务完成！{comp['name']}加入队伍！")
        self.show_page("explore")

    def _bt_player_dead(self):
        if self.p["hp"] > 0: return False
        self.p["hp"] = 0; self.p["game_over"] = True
        self.log("你被打倒了……游戏结束。")
        self._game_over_screen(victory=False)
        return True

    def _game_over_screen(self, victory=False):
        self._clear_content()
        for b in self.nav_buttons.values(): b.configure(state="disabled", bg=PANEL)
        f = tk.Frame(self.content, bg=BG); f.pack(expand=True)
        if victory:
            tk.Label(f, text="胜  利", font=("Microsoft YaHei UI",28,"bold"),
                     bg=BG, fg=GOLD).pack(pady=(120,10))
            tk.Label(f, text="你击败了魔王，黑暗退散，大陆重归和平！",
                     font=FONT, bg=BG, fg=FG).pack(pady=4)
        else:
            tk.Label(f, text="游 戏 结 束", font=("Microsoft YaHei UI",28,"bold"),
                     bg=BG, fg=DANGER).pack(pady=(120,10))
            tk.Label(f, text="你倒下了，黑暗依旧笼罩着这片大陆……",
                     font=FONT, bg=BG, fg=FG_DIM).pack(pady=4)
        make_button(f, "读取存档", self._revive_load, accent=True, width=14).pack(pady=(20,6))
        make_button(f, "重新开始", self._revive_restart, width=14).pack(pady=6)

    def _revive_load(self):
        for b in self.nav_buttons.values(): b.configure(state="normal")
        self.do_load()

    def _revive_restart(self):
        for b in self.nav_buttons.values(): b.configure(state="normal")
        self.p["game_over"] = False
        self.do_restart()
        self.show_page("explore")

    def _bt_enemy_turn(self):
        bt = self.bt
        if bt["over"]: return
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
                self.log(f"{m['name']}攻击了你，防御减半，受到 {dmg} 点伤害！")
            else:
                self.log(f"{m['name']}攻击了你，受到 {dmg} 点伤害！")
        else:
            c = self.p["companions"][target]
            cmax, catk, cdef = calc_companion_stats(target)
            dmg = max(1, m["attack"] - cdef)
            c["current_hp"] -= dmg
            self.log(f"{m['name']}攻击{c['name']}，造成 {dmg} 点伤害！")
            if c["current_hp"] <= 0:
                c["current_hp"] = 0
                self.log(f"{c['name']}倒地了！")
        bt["defending"] = False

    def _bt_after_action(self, defending=False):
        if self.bt["over"]: return
        if self.bt["hp"] <= 0:
            self._bt_victory(); return
        self.bt["defending"] = bool(defending)
        self._bt_enemy_turn()
        if self._bt_player_dead(): return
        self.show_page("battle")

    def bt_attack(self):
        if not self.bt or self.bt["over"]: return
        atk, df, mx = calc_total_stats()
        dmg = max(1, atk - random.randint(0,3))
        self.bt["hp"] -= dmg
        self.log(f"你发起攻击，造成 {dmg} 点伤害！")
        self._bt_after_action()

    def bt_skill(self):
        if not self.bt or self.bt["over"]: return
        opts = [(f"{skill_data[s]['name']}   MP{skill_data[s]['mp_cost']}   {skill_data[s]['desc']}", s)
                for s in self.p["skills"]]
        sid = self.ask_choice("选择技能", opts)
        if sid is None: return
        sk = skill_data[sid]
        if self.p["mp"] < sk["mp_cost"]:
            self.log("魔力不足！"); return
        self.p["mp"] -= sk["mp_cost"]
        atk, df, mx = calc_total_stats()
        if "damage" in sk:
            self.bt["hp"] -= sk["damage"]
            self.log(f"释放【{sk['name']}】，造成 {sk['damage']} 伤害！")
        if "heal" in sk:
            heal = sk["heal"] + self.p["affection"].get("ella", 0) // 10
            self.p["hp"] = min(mx, self.p["hp"] + heal)
            self.log(f"释放【{sk['name']}】，恢复 {heal} 生命！")
        self._bt_after_action()

    def bt_companion_skill(self):
        if not self.bt or self.bt["over"]: return
        alive = [cid for cid in self.p["team"] if self.p["companions"][cid]["current_hp"] > 0]
        if not alive:
            self.log("队伍伙伴全部倒地！"); return
        opts = []
        for cid in alive:
            c = self.p["companions"][cid]
            sk = companion_skill_data[c["skill"]]
            opts.append((f"{c['name']}  释放【{sk['name']}】 MP{sk['mp_cost']}", cid))
        cid = self.ask_choice("选择伙伴释放技能", opts)
        if cid is None: return
        c = self.p["companions"][cid]
        sk = companion_skill_data[c["skill"]]
        if c["current_mp"] < sk["mp_cost"]:
            self.log(f"{c['name']}魔力不足！"); return
        c["current_mp"] -= sk["mp_cost"]
        self.log(f"{c['name']}释放【{sk['name']}】！")
        if "damage" in sk:
            self.bt["hp"] -= sk["damage"]
            self.log(f"造成 {sk['damage']} 伤害！")
        if "heal" in sk:
            tgt = random.choice(alive)
            tc = self.p["companions"][tgt]
            tmax, _, _ = calc_companion_stats(tgt)
            tc["current_hp"] = min(tmax, tc["current_hp"] + sk["heal"])
            self.log(f"恢复{tc['name']} {sk['heal']} 生命！")
        if cid not in self.bt["participated"]: self.bt["participated"].append(cid)
        self._bt_after_action()

    def bt_team_attack(self):
        if not self.bt or self.bt["over"]: return
        if not self.p["team"]:
            self.log("队伍中没有伙伴。"); return
        for cid in self.p["team"]:
            c = self.p["companions"][cid]
            if c["current_hp"] <= 0:
                self.log(f"{c['name']}已倒地，无法行动！"); continue
            cmax, catk, cdef = calc_companion_stats(cid)
            dmg = max(1, catk - random.randint(0,2))
            self.bt["hp"] -= dmg
            self.log(f"{c['name']}出手，造成 {dmg} 伤害！")
            if cid not in self.bt["participated"]: self.bt["participated"].append(cid)
        self._bt_after_action()

    def bt_use_item(self):
        if not self.bt or self.bt["over"]: return
        usable = [(i, it) for i, it in enumerate(self.p["inventory"]) if it.get("type") == "consume"]
        if not usable:
            self.log("没有可用的消耗品！"); return
        opts = [(f"{it['name']}   {it.get('desc','')}", i) for i, it in usable]
        idx = self.ask_choice("使用道具", opts)
        if idx is None or idx >= len(self.p["inventory"]): return
        item = self.p["inventory"][idx]
        atk, df, mx = calc_total_stats()
        tgt_opts = [(f"{self.p['name']}（自己）   HP {self.p['hp']}/{mx}", "player")]
        for cid in self.p["team"]:
            c = self.p["companions"][cid]
            if c["current_hp"] > 0:
                cmax, _, _ = calc_companion_stats(cid)
                tgt_opts.append((f"{c['name']}   HP {c['current_hp']}/{cmax}", cid))
        target = self.ask_choice("选择目标", tgt_opts)
        if target is None: return
        if target == "player":
            if "hp" in item:
                v = item["hp"] + self.p["affection"].get("lina", 0) // 10
                self.p["hp"] = min(mx, self.p["hp"] + v)
                self.log(f"恢复 {v} HP！")
            if "mp" in item:
                self.p["mp"] = min(self.p["max_mp"], self.p["mp"] + item["mp"])
                self.log(f"恢复 {item['mp']} MP！")
        else:
            c = self.p["companions"][target]
            cmax, _, _ = calc_companion_stats(target)
            if "hp" in item:
                c["current_hp"] = min(cmax, c["current_hp"] + item["hp"])
                self.log(f"{c['name']}恢复 {item['hp']} HP！")
            if "mp" in item:
                c["current_mp"] = min(c["base_mp"], c["current_mp"] + item["mp"])
                self.log(f"{c['name']}恢复 {item['mp']} MP！")
        self.p["inventory"].pop(idx)
        self._bt_after_action()

    def bt_defend(self):
        if not self.bt or self.bt["over"]: return
        regen = max(3, self.p["max_mp"] // 10)
        self.p["mp"] = min(self.p["max_mp"], self.p["mp"] + regen)
        self.log(f"你摆出防御姿态，恢复 {regen} 魔力（受伤减半）。")
        self._bt_after_action(defending=True)

    def bt_flee(self):
        if not self.bt or self.bt["over"]: return
        if random.random() > 0.5:
            self.log("逃跑成功！")
            self.bt["over"] = True
            self.show_page("explore"); return
        self.log("逃跑失败！怪物发动攻击！")
        self.bt["defending"] = False
        self._bt_enemy_turn()
        if self._bt_player_dead(): return
        self.show_page("battle")


def main():
    app = GameApp()
    app.mainloop()


if __name__ == "__main__":
    main()