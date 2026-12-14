import random
import time
import json
import os
import sys
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

def print_slow(text, delay=0.03):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(delay)
    print()

# ===================== 伙伴定义 =====================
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

# =====================【女主养成模块：完整定义 + 战斗属性】=====================
heroine_def = {
    "lina": {
        "name":"莉娜","race":"人类","role":"青梅竹马·料理师",
        "personality":"温柔善良的村庄少女，从小与你一起长大，最擅长烹饪，总是默默照顾着你。",
        "hometown":"冒险者村庄","fav_gift":"sweet_cake",
        "buff_desc":"使用回复道具时，恢复量额外提升（好感度/10）",
        "confess_line":"其实我……从很久以前就喜欢你了。今后也请让我一直陪在你身边。",
        # 战斗属性
        "base_hp":75,"current_hp":75,"base_atk":14,"base_def":7,"base_mp":40,"current_mp":40,
        "level":1,"exp":0,"in_team":False,"met":True,
        "skill":"lina_slash",
        "equip":{"weapon":None,"armor":None},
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
        "hometown":"精灵森林","fav_gift":"moonlight_flower",
        "buff_desc":"释放治愈术时，恢复量额外提升（好感度/10）",
        "confess_line":"精灵的寿命很长，而我愿意把这漫长的时光，都交付给你。",
        "base_hp":60,"current_hp":60,"base_atk":20,"base_def":4,"base_mp":70,"current_mp":70,
        "level":1,"exp":0,"in_team":False,"met":True,
        "skill":"ella_heal",
        "equip":{"weapon":None,"armor":None},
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
        "hometown":"王国都城","fav_gift":"practice_sword",
        "buff_desc":"主角攻击力提升（好感度/20）",
        "confess_line":"作为一名骑士，我发誓守护你；而作为一个人，我……想一直与你并肩。",
        "base_hp":90,"current_hp":90,"base_atk":22,"base_def":12,"base_mp":30,"current_mp":30,
        "level":1,"exp":0,"in_team":False,"met":True,
        "skill":"sella_strike",
        "equip":{"weapon":None,"armor":None},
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

heroine_skill_data = {
    "lina_slash":   {"name":"家园斩","mp_cost":12,"damage":28,"desc":"莉娜挥出守护之剑"},
    "ella_heal":    {"name":"月华治愈","mp_cost":18,"heal":45,"desc":"艾拉借月光花之力治疗全队"},
    "sella_strike": {"name":"骑士誓约斩","mp_cost":15,"damage":35,"desc":"塞拉以骑士之誓重击敌人"}
}

AFFECTION_STAGES = [
    (0,   "陌生"),
    (10,  "相识"),
    (30,  "友好"),
    (60,  "亲密"),
    (90,  "挚友"),
    (100, "恋人")
]

# ============【扩展怪物表】============
monsters = {
    "slime":         {"name":"史莱姆","hp":30,"attack":8,"reward_gold":20,"exp":10,"drop_table":["potion_hp","iron_sword",None]},
    "wolf":          {"name":"野狼","hp":50,"attack":12,"reward_gold":35,"exp":18,"drop_table":["potion_hp","leather_armor",None,"big_hp_potion"]},
    "mushroom":      {"name":"毒蘑菇怪","hp":40,"attack":10,"reward_gold":28,"exp":14,"drop_table":["potion_hp","potion_mp",None]},
    "forest_spider": {"name":"森林蜘蛛","hp":45,"attack":13,"reward_gold":32,"exp":16,"drop_table":["frost_dagger","potion_hp",None]},
    "goblin":     {"name":"哥布林","hp":45,"attack":10,"reward_gold":30,"exp":15,"drop_table":["iron_sword","potion_mp",None]},
    "cave_bat":   {"name":"洞穴蝙蝠","hp":35,"attack":14,"reward_gold":26,"exp":13,"drop_table":["potion_mp",None]},
    "stone_golem":{"name":"石魔像","hp":90,"attack":16,"reward_gold":70,"exp":35,"drop_table":["iron_armor","iron_ore","chain_armor"]},
    "mine_worm":  {"name":"矿洞蠕虫","hp":70,"attack":15,"reward_gold":55,"exp":28,"drop_table":["iron_ore","steel_ingot","potion_hp"]},
    "skeleton":  {"name":"骷髅兵","hp":65,"attack":17,"reward_gold":50,"exp":26,"drop_table":["bronze_sword","potion_hp",None]},
    "ghost":     {"name":"幽魂","hp":55,"attack":19,"reward_gold":60,"exp":30,"drop_table":["shadow_knife","potion_mp"]},
    "ruin_guard":{"name":"遗迹守卫","hp":110,"attack":20,"reward_gold":95,"exp":45,"drop_table":["plate_armor","steel_ingot","big_hp_potion"]},
    "curse_mage":{"name":"诅咒法师","hp":75,"attack":24,"reward_gold":90,"exp":42,"drop_table":["mage_robe","big_mp_potion","elven_bow"]},
    "snow_wolf":  {"name":"雪狼","hp":85,"attack":20,"reward_gold":75,"exp":36,"drop_table":["leather_armor","big_hp_potion",None]},
    "frost_troll":{"name":"冰霜巨魔","hp":140,"attack":26,"reward_gold":130,"exp":60,"drop_table":["ice_staff","plate_armor","big_hp_potion"]},
    "snow_yeti":  {"name":"雪怪","hp":120,"attack":22,"reward_gold":110,"exp":50,"drop_table":["chain_armor","big_hp_potion"]},
    "ice_element":{"name":"冰元素","hp":95,"attack":28,"reward_gold":120,"exp":55,"drop_table":["frost_dagger","big_mp_potion"]},
    "pirate":      {"name":"海盗","hp":80,"attack":21,"reward_gold":85,"exp":38,"drop_table":["bronze_sword","potion_hp","leather_armor"]},
    "sea_serpent": {"name":"海蛇","hp":130,"attack":25,"reward_gold":140,"exp":62,"drop_table":["wind_spear","big_hp_potion"]},
    "crab_monster":{"name":"巨蟹怪","hp":150,"attack":18,"reward_gold":120,"exp":55,"drop_table":["plate_armor","steel_ingot"]},
    "zombie":     {"name":"僵尸","hp":100,"attack":22,"reward_gold":90,"exp":42,"drop_table":["blood_axe","potion_hp"]},
    "wraith":     {"name":"怨灵","hp":85,"attack":26,"reward_gold":110,"exp":50,"drop_table":["shadow_cloak","big_mp_potion"]},
    "bone_mage":  {"name":"骸骨法师","hp":105,"attack":30,"reward_gold":140,"exp":65,"drop_table":["void_scythe","big_mp_potion"]},
    "death_herald":{"name":"死神使者","hp":200,"attack":34,"reward_gold":220,"exp":100,"drop_table":["abyss_dagger","abyss_armor"]},
    "hell_hound":  {"name":"地狱犬","hp":150,"attack":32,"reward_gold":160,"exp":80,"drop_table":["blood_axe","big_hp_potion"]},
    "dragon_guard":{"name":"龙裔卫兵","hp":180,"attack":36,"reward_gold":200,"exp":95,"drop_table":["titan_greatsword","titan_armor"]},
    "black_dragon":{"name":"黑龙","hp":260,"attack":40,"reward_gold":320,"exp":150,"drop_table":["dragon_axe","dragon_scale_armor"]},
    "demon":       {"name":"魔王","hp":500,"attack":50,"reward_gold":9999,"exp":999,"drop_table":["celestial_blade","celestial_armor","super_hp_potion"]},
}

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

shop_item_data = {
    "potion_hp":       {"name":"红药水","desc":"恢复30HP","type":"consume","hp":30,"price":30},
    "potion_mp":       {"name":"蓝药水","desc":"恢复25MP","type":"consume","mp":25,"price":40},
    "big_hp_potion":   {"name":"大生命药剂","desc":"恢复60HP","type":"consume","hp":60,"price":70},
    "big_mp_potion":   {"name":"大魔力药剂","desc":"恢复50MP","type":"consume","mp":50,"price":80},
    "super_hp_potion": {"name":"超级生命药","desc":"恢复150HP","type":"consume","hp":150,"price":180},
    "super_mp_potion": {"name":"超级魔力药","desc":"恢复120MP","type":"consume","mp":120,"price":200},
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
    "flower_bouquet":       {"name":"鲜花束","desc":"赠送女主 +10好感","type":"gift","affection":10,"key":"flower_bouquet","price":50},
    "sweet_cake":           {"name":"甜点蛋糕","desc":"赠送女主 +12好感（莉娜最爱）","type":"gift","affection":12,"key":"sweet_cake","price":80},
    "moonlight_flower":     {"name":"月光花束","desc":"赠送女主 +15好感（艾拉最爱）","type":"gift","affection":15,"key":"moonlight_flower","price":100},
    "practice_sword":       {"name":"精制短剑","desc":"赠送女主 +20好感（塞拉最爱）","type":"gift","affection":20,"key":"practice_sword","price":200},
    "gem_pendant":          {"name":"宝石吊坠","desc":"赠送女主 +25好感","type":"gift","affection":25,"key":"gem_pendant","price":300},
    "music_box":            {"name":"八音盒","desc":"赠送女主 +35好感","type":"gift","affection":35,"key":"music_box","price":500},
    "dragon_scale_necklace":{"name":"龙鳞项链","desc":"赠送女主 +50好感","type":"gift","affection":50,"key":"dragon_scale_necklace","price":800},
    "iron_ore":   {"name":"铁矿石","desc":"托伦锻造装备材料","type":"material","price":40},
    "steel_ingot":{"name":"钢锭","desc":"高级锻造材料","type":"material","price":120},
    "dragon_ore": {"name":"龙晶矿","desc":"顶级锻造材料","type":"material","price":400},
}

scene_data = {
    "forest_entrance": {"name":"森林入口","desc":"茂密森林的入口，能听到鸟兽声响","unlock":True,"can_battle":["slime","wolf","mushroom","forest_spider"]},
    "village":         {"name":"冒险者村庄","desc":"宁静的小村庄，有商店与居民","unlock":True,"can_battle":[]},
    "cave":            {"name":"幽暗洞穴","desc":"黑漆漆的矿洞，里面藏着矿石与危险","unlock":False,"can_battle":["goblin","cave_bat","stone_golem","mine_worm"]},
    "ruin":            {"name":"古老遗迹","desc":"破碎的古代神殿，封印着秘密","unlock":False,"can_battle":["skeleton","ghost","ruin_guard","curse_mage"]},
    "snow":            {"name":"雪原","desc":"冰天雪地的北方荒原","unlock":False,"can_battle":["snow_wolf","frost_troll","snow_yeti","ice_element"]},
    "harbor":          {"name":"港湾","desc":"渔船停靠的港口","unlock":False,"can_battle":["pirate","sea_serpent","crab_monster"]},
    "graveyard":       {"name":"墓园","desc":"寂静墓地，亡灵徘徊于此","unlock":False,"can_battle":["zombie","wraith","bone_mage","death_herald"]},
    "dragon_unlock":   {"name":"龙域","desc":"巨龙栖息之地，魔王的据点","unlock":False,"can_battle":["hell_hound","dragon_guard","black_dragon","demon"]}
}

skill_data = {
    "power_strike": {"name":"强力一击","mp_cost":15,"damage":25,"desc":"消耗魔力打出强力一击"},
    "heal": {"name":"治愈术","mp_cost":20,"heal":30,"desc":"恢复自身生命值"}
}

# =====================【全地图可互动NPC】=====================
npc_data = {
    "herbalist": {"name":"采药人","scene":"forest_entrance","dialog":["月光花生长在森林深处的小溪旁，会散发银色微光。","采集草药时要小心毒蘑菇怪，别被它喷到。","这片森林药材丰富，红药水的原料就来自这里。"]},
    "lost_traveler": {"name":"迷路的旅人","scene":"forest_entrance","dialog":["我本想去冒险者村庄，却在森林里迷了路……","沿着一路向东走，就能看到村庄的炊烟。","谢谢你为我指路！这点心意请务必收下。"],"reward_gold":20,"once":True},
    "tree_spirit": {"name":"树之精灵","scene":"forest_entrance","dialog":["森林能听见你的脚步声，旅人。","黑暗力量正悄悄腐蚀树根，请务必小心。","愿自然的祝福与你同在。"],"action":"bless_heal"},
    "elder": {"name":"村长","scene":"village","dialog":["欢迎来到冒险者村庄！森林深处的泉水被黑暗力量污染了……","如果你愿意帮忙收集月光花净化泉水，我会很感激。","洞穴藏有珍贵矿石，但洞穴大门紧锁，需要古老钥匙。","收集完3朵月光花，泉水就可以净化完成。"],"dialog_after_moonflower":["感谢你净化泉水！村子水源恢复清澈，村民都很感激你。","黑暗力量正在这片大陆蔓延，你一定要小心魔王。","如果你继续冒险，村庄永远是你的落脚点。"]},
    "hunter": {"name":"老猎人","scene":"village","dialog":["森林里野狼很多，小心一点。","听说遗迹里藏着古老宝物，但被怪物占领了。","雪原在北方，那里寒冷刺骨，野兽凶猛。"],"dialog_after_ruin":["你已经找到了遗迹！那里埋藏古代文明的秘密，小心亡灵。","墓园就在遗迹附近，亡魂常年徘徊。"],"action":"unlock_ruin"},
    "merchant": {"name":"旅行商人","scene":"village","dialog":["我出售各种药品和装备，需要就告诉我。","港湾在东边，等你实力足够就能前往。"],"dialog_rich":["哇，你看起来装备精良！看来冒险收获丰厚。","需要大量补给随时找我。"],"action":"shop"},
    "baker": {"name":"面包师","scene":"village","dialog":["刚出炉的面包，香气扑鼻！","冒险前吃顿饱饭，才有力气战斗。","给，这是刚烤好的，拿去补充体力吧。"],"gift_item":"potion_hp","once":True},
    "blacksmith_apprentice": {"name":"铁匠学徒","scene":"village","dialog":["我师父托伦出远门了，我还没学成手艺。","锻造需要铁矿石和钢锭。","若见到托伦，请替我向他问好。"]},
    "village_child": {"name":"村中孩童","scene":"village","dialog":["你是冒险者吗？好厉害！","能给我讲讲外面的故事吗？","我把这颗漂亮的石头送给你！"],"gift_item":"iron_ore","once":True},
    "miner": {"name":"矿工","scene":"cave","dialog":["这里的矿石品质不错，但要小心石魔像。","矿洞蠕虫会突然从土里钻出来。","铁矿石和钢锭都能在这里挖到。"]},
    "mysterious_merchant": {"name":"神秘商人","scene":"cave","dialog":["在洞穴里摆摊，生意倒也清静。","我这里有稀奇古怪的货物。","要买点什么吗？"],"action":"shop"},
    "cave_explorer": {"name":"洞穴探险家","scene":"cave","dialog":["我在地图上标记了矿石富集区。","再往里走会更危险，量力而行。","传说洞穴深处藏着通往古老遗迹的秘密通道。"]},
    "archaeologist": {"name":"考古学家","scene":"ruin","dialog":["这座遗迹属于失落的古代文明。","遗迹深处的封印，与魔王的力量有关。","北方的雪原，埋藏着更多真相。"],"action":"unlock_snow"},
    "ghost_scholar": {"name":"幽灵学者","scene":"ruin","dialog":["我生前研究这片遗迹，死后仍在探索。","不要害怕，亡灵并非都是敌人。","我可以为你恢复一些魔力。"],"action":"bless_mp"},
    "snow_hunter": {"name":"雪原猎人","scene":"snow","dialog":["冰霜巨魔的巢穴在雪山深处。","雪怪皮糙肉厚，别硬碰硬。","东边是港湾，那里有通往海外的船只。"],"action":"unlock_harbor"},
    "snow_maiden": {"name":"雪女","scene":"snow","dialog":["这片雪原是我的故乡。","你的善意，我能感受到。","愿冰雪庇护你前行。"],"action":"bless_def"},
    "ice_merchant": {"name":"冰晶商人","scene":"snow","dialog":["我在雪原采集冰晶制作饰品。","要不要看看我的货物？","雪原的怪物身上有不少好东西。"],"action":"shop"},
    "captain": {"name":"老船长","scene":"harbor","dialog":["我年轻的时候，驾船远航过许多地方。","港湾南边有片墓园，常年阴气森森。","海上风浪再大，也大不过人心。"],"action":"unlock_graveyard"},
    "fisherman": {"name":"渔夫","scene":"harbor","dialog":["海蛇最近很猖獗，渔船都不敢出海了。","巨蟹怪的钳子能夹断缆绳。","今天收获不错，分你一条鱼补补身子。"],"gift_item":"potion_hp","once":True},
    "sea_merchant": {"name":"海上商人","scene":"harbor","dialog":["我从海外带回许多稀有货物。","要看看吗？都是好东西。","金币带够了吗？"],"action":"shop"},
    "gravekeeper": {"name":"守墓人","scene":"graveyard","dialog":["这里是亡者安息之地，请保持肃静。","死神使者是魔王的爪牙，盘踞在墓园深处。","击败墓园深处的邪恶，通往龙域的道路就会显现。"],"action":"unlock_dragon"},
    "undead_priest": {"name":"亡灵牧师","scene":"graveyard","dialog":["我以圣光安抚亡魂，也安抚生者。","你的队伍中若有人受伤，我可以帮忙。","愿圣光与你同在。"],"action":"heal_team"},
    "dragon_elder": {"name":"龙族长老","scene":"dragon_unlock","dialog":["年轻的勇者，你终于来到了龙域。","黑龙被魔王腐蚀了心智，已非我族。","击败黑龙与魔王，还大陆以和平。"],"action":"bless_all"},
    "fallen_hero": {"name":"堕落的勇士","scene":"dragon_unlock","dialog":["我曾挑战魔王，却败于黑暗之下。","不要重蹈我的覆辙，勇者。","这把武器，或许能帮到你。"],"gift_item":"phoenix_wand","once":True}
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
    "heroines": heroine_def,
    "team": [],
    "owned_clothes": [],
    "wearing": {"player": None,"lina": None,"ella": None,"sella": None},
    "equip": {"weapon": None,"armor": None},
    "skills": ["power_strike", "heal"],
    "cave_unlock": False,
    "village_unlock": True,
    "ruin_unlock": False,
    "snow_unlock": False,
    "harbor_unlock": False,
    "graveyard_unlock": False,
    "dragon_unlock": False,
    "have_iron_ore": False
}

# ===================== 属性计算 =====================
def calc_total_stats():
    atk = player["base_attack"]
    df = player["base_defense"]
    maxhp = player["max_hp"]
    if player["equip"]["weapon"]: atk += player["equip"]["weapon"]["atk"]
    if player["equip"]["armor"]: df += player["equip"]["armor"]["def"]
    cloth_id = player["wearing"].get("player")
    if cloth_id and cloth_id in clothes_data:
        b = clothes_data[cloth_id].get("bonus", {})
        atk += b.get("atk", 0); df += b.get("def", 0)
    atk += player["affection"].get("sella", 0) // 20
    return atk, df, maxhp

def calc_companion_stats(cid):
    comp = player["companions"][cid]
    maxhp = comp["base_hp"]; atk = comp["base_atk"]; df = comp["base_def"]
    if comp["equip"]["weapon"]: atk += comp["equip"]["weapon"]["atk"]
    if comp["equip"]["armor"]: df += comp["equip"]["armor"]["def"]
    return maxhp, atk, df

def calc_heroine_stats(hid):
    h = player["heroines"][hid]
    maxhp = h["base_hp"]; atk = h["base_atk"]; df = h["base_def"]
    if h.get("equip"):
        if h["equip"]["weapon"]: atk += h["equip"]["weapon"]["atk"]
        if h["equip"]["armor"]: df += h["equip"]["armor"]["def"]
    cloth_id = player["wearing"].get(hid)
    if cloth_id and cloth_id in clothes_data:
        b = clothes_data[cloth_id].get("bonus", {})
        atk += b.get("atk", 0); df += b.get("def", 0)
    return maxhp, atk, df

# ===================== 等级经验 =====================
def gain_exp(amount):
    player["exp"] += amount
    print_slow(f"✨获得经验 {amount} 点！（{player['exp']}/{player['next_exp']}）")
    leveled = False
    while player["exp"] >= player["next_exp"]:
        player["exp"] -= player["next_exp"]
        player["level"] += 1
        player["max_hp"] += 15; player["max_mp"] += 8
        player["base_attack"] += 3; player["base_defense"] += 2
        player["hp"] = player["max_hp"]; player["mp"] = player["max_mp"]
        player["next_exp"] = int(player["next_exp"] * 1.5)
        leveled = True
    if leveled:
        print_slow(f"🎉升级！当前等级 Lv.{player['level']}，属性全面提升，HP/MP已回满！")

def gain_companion_exp(cid, amount):
    comp = player["companions"][cid]
    comp.setdefault("level", 1); comp.setdefault("exp", 0)
    comp["exp"] += amount; need = 50 * comp["level"]; leveled = False
    while comp["exp"] >= need:
        comp["exp"] -= need; comp["level"] += 1
        comp["base_hp"] += 8; comp["base_atk"] += 2
        comp["base_def"] += 1; comp["base_mp"] += 5
        comp["current_hp"] = comp["base_hp"]; comp["current_mp"] = comp["base_mp"]
        need = 50 * comp["level"]; leveled = True
    if leveled:
        print_slow(f"🌟{comp['name']}升级到 Lv.{comp['level']}！HP/MP已回满。")

def gain_heroine_exp(hid, amount):
    h = player["heroines"][hid]
    h.setdefault("level", 1); h.setdefault("exp", 0)
    h["exp"] += amount; need = 60 * h["level"]; leveled = False
    while h["exp"] >= need:
        h["exp"] -= need; h["level"] += 1
        h["base_hp"] += 10; h["base_atk"] += 3
        h["base_def"] += 1; h["base_mp"] += 6
        h["current_hp"] = h["base_hp"]; h["current_mp"] = h["base_mp"]
        need = 60 * h["level"]; leveled = True
    if leveled:
        print_slow(f"💗{h['name']}升级到 Lv.{h['level']}！HP/MP已回满。")

# ===================== 任务检测 =====================
def check_quest_complete():
    for q in player["quest_list"]:
        if q["complete"]: continue
        if q["id"] == "cave_iron" and player["have_iron_ore"] and q["progress"] < q["target"]:
            q["progress"] = 1
        for cid, comp in player["companions"].items():
            if comp["recruit_quest"] == q["id"] and q["progress"] >= q["target"]:
                q["complete"] = True; comp["recruited"] = True
                if cid not in player["team"]: player["team"].append(cid)
                print_slow(f"\n🎉任务完成！【{q['desc']}】")
                print_slow(f"{comp['name']}正式加入你的队伍！")
    if player["quest_moonflower"] and player["moonflower_count"] >= 3 and not player["moonflower_done"]:
        print_slow("\n🎉月光花任务完成！泉水被净化。")
        player["quest_moonflower"] = False; player["moonflower_done"] = True

# ===================== 任务日志 =====================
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
    for hid, h in player["heroines"].items():
        aff = player["affection"].get(hid, 0)
        print_slow(f"{h['name']}：Lv.{h.get('level',1)} 好感 {aff} | {affection_stage(hid, aff)} | {'队伍中' if h.get('in_team') else '营地'}")
    print_slow("\n【伙伴招募任务】")
    has_recruit_quest = False
    for cid, comp in player["companions"].items():
        if not comp["recruited"]:
            has_recruit_quest = True
            print_slow(f"{comp['name']}：招募任务【{comp['recruit_quest']}】待完成")
    if not has_recruit_quest: print_slow("所有伙伴招募任务已完成 / 暂无招募任务")
    print_slow("\n【其他任务】")
    if len(player["quest_list"]) == 0:
        print_slow("暂无额外任务")
    else:
        for q in player["quest_list"]:
            status = "✅已完成" if q["complete"] else "🔄进行中"
            print_slow(f"{q['desc']} 进度：{q['progress']}/{q['target']} | {status}")
    print_slow("\n按回车返回"); input()

# ===================== 营地休息 =====================
def camp_rest():
    print_slow("\n===== ⛺营地休息 =====")
    full_hp_player = calc_total_stats()[2]
    player["hp"] = full_hp_player; player["mp"] = player["max_mp"]
    for cid in player["companions"]:
        comp = player["companions"][cid]
        max_c_hp, _, _ = calc_companion_stats(cid)
        comp["current_hp"] = max_c_hp; comp["current_mp"] = comp["base_mp"]
    for hid, h in player["heroines"].items():
        chp, _, _ = calc_heroine_stats(hid)
        h["current_hp"] = chp; h["current_mp"] = h["base_mp"]
    print_slow("✅全队（含女主）血量完全恢复，所有人魔力回满！")
    input("按回车返回")

# ===================== 伙伴对话 =====================
def talk_companion(companion_id):
    comp = player["companions"][companion_id]
    print_slow(f"\n【{comp['name']} | {comp['race']} | {comp['role']}】")
    if comp["recruited"]:
        aff = comp["affection"]
        if aff < 30: pool = comp["dialog_low"]
        elif aff < 70: pool = comp["dialog_mid"]
        else: pool = comp["dialog_high"]
        print_slow(f"{comp['name']}：{random.choice(pool)}")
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
        exist = any(q["id"] == comp["recruit_quest"] for q in player["quest_list"])
        if not exist:
            player["quest_list"].append({
                "id": comp["recruit_quest"],
                "desc": f"招募{comp['name']}，完成【{comp['recruit_quest']}】",
                "progress": 0, "target": 1, "complete": False
            })
            print_slow(f"📜接取招募支线：{comp['recruit_quest']}，前往任务日志查看进度！")
        else:
            print_slow("你已经接取该任务了，去完成任务再来找他！")

# ===================== 背包 =====================
def inventory_page():
    print_slow("\n===== 🎒背包 =====")
    if len(player["inventory"]) == 0:
        print_slow("背包空空如也"); input("回车返回"); return
    for idx, it in enumerate(player["inventory"]):
        print_slow(f"{idx+1}. {it['name']} | {it['desc']}")
    print_slow("\n选择物品序号查看详情，0返回")
    sel = input(">>> ")
    if not sel.isdigit(): return
    sel_idx = int(sel) - 1
    if sel_idx < 0 or sel_idx >= len(player["inventory"]): return
    it = player["inventory"][sel_idx]
    print_slow(f"\n【{it['name']}】{it['desc']}")
    print_slow("1.使用  2.穿戴  3.丢弃  其他返回")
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
            if player["equip"]["weapon"]: player["inventory"].append(player["equip"]["weapon"])
            player["equip"]["weapon"] = it; player["inventory"].pop(sel_idx)
            print_slow(f"✅装备武器：{it['name']}")
        elif it["type"] == "armor":
            if player["equip"]["armor"]: player["inventory"].append(player["equip"]["armor"])
            player["equip"]["armor"] = it; player["inventory"].pop(sel_idx)
            print_slow(f"✅装备防具：{it['name']}")
        else: print_slow("❌该物品不是武器或防具！")
    if action == "3":
        if it["type"] == "quest":
            print_slow(f"❌ {it['name']} 是任务道具，不能丢弃！"); return
        player["inventory"].pop(sel_idx); print_slow(f"丢弃了 {it['name']}")

# ===================== 服装店 =====================
def clothing_shop():
    print_slow("\n===== 👗服装商店 =====")
    for cid, data in clothes_data.items():
        b = data.get("bonus", {})
        bstr = " ".join(f"{k}+{v}" for k, v in b.items()) if b else "无加成"
        print_slow(f"{cid} : {data['name']} [{bstr}] 价格:{data['price']}金币")
    print_slow("输入服装ID购买，0离开")
    buy_id = input(">>> ")
    if buy_id == "0": return
    if buy_id in clothes_data:
        if buy_id in player["owned_clothes"]:
            print_slow("你已经拥有这件服装！")
        elif player["gold"] >= clothes_data[buy_id]["price"]:
            player["gold"] -= clothes_data[buy_id]["price"]
            player["owned_clothes"].append(buy_id)
            print_slow(f"购买成功：{clothes_data[buy_id]['name']}")
        else: print_slow("金币不足！")
    else: print_slow("不存在这件服装")

# ===================== 主角换装 =====================
def wear_clothes():
    print_slow("\n===== 👗 更换服装 =====")
    if not player["owned_clothes"]:
        print_slow("你还没有任何服装！"); input("回车返回"); return
    current = player["wearing"].get("player")
    cur_name = clothes_data[current]["name"] if current else "无"
    print_slow(f"当前穿着：{cur_name}")
    print_slow("0. 脱下服装")
    for idx, cid in enumerate(player["owned_clothes"]):
        c = clothes_data[cid]; b = c.get("bonus", {})
        bstr = " ".join(f"{k}+{v}" for k, v in b.items()) if b else "无加成"
        mark = " ★当前" if current == cid else ""
        print_slow(f"{idx+1}. {c['name']} [{bstr}]{mark}")
    print_slow("输入编号更换，-1 返回")
    sel = input(">>> ")
    if not sel.lstrip("-").isdigit(): return
    n = int(sel)
    if n == -1: return
    if n == 0:
        player["wearing"]["player"] = None
        print_slow("你脱下了服装。"); input("回车返回"); return
    if 1 <= n <= len(player["owned_clothes"]):
        cid = player["owned_clothes"][n-1]
        player["wearing"]["player"] = cid
        print_slow(f"✅你穿上了【{clothes_data[cid]['name']}】")
    input("回车返回")

# ====================================================================
# ==================== 💕 女主养成模块（完整） ====================
# ====================================================================
def affection_stage(hid, aff):
    if player.get("heroine_confess", {}).get(hid):
        return "💍恋人"
    stage = "陌生"
    for need, name in AFFECTION_STAGES:
        if aff >= need: stage = name
    if aff >= 100 and not player.get("heroine_confess", {}).get(hid):
        stage = "💘挚友（可告白）"
    return stage

def heroine_menu():
    print_slow("\n===== 💕 女主养成 =====")
    print_slow("培养与三位女主的感情，解锁专属对话、羁绊效果与战斗参与！")
    hlist = list(player["heroines"].items())
    for i, (hid, h) in enumerate(hlist):
        aff = player["affection"].get(hid, 0)
        team = "✅队伍中" if h.get("in_team") else "🏕️营地"
        print_slow(f"{i+1}. {h['name']}（{h['race']}·{h['role']}）Lv.{h.get('level',1)} 好感:{aff} | {affection_stage(hid, aff)} | {team}")
    print_slow("0. 返回")
    sel = input(">>> ")
    if not sel.isdigit() or int(sel) == 0: return
    si = int(sel) - 1
    if si < 0 or si >= len(hlist): print_slow("序号无效！"); return
    heroine_detail(hlist[si][0])

def heroine_detail(hid):
    h = player["heroines"][hid]
    while True:
        aff = player["affection"].get(hid, 0)
        stage = affection_stage(hid, aff)
        hmax, hatk, hdef = calc_heroine_stats(hid)
        print_slow(f"\n===== 【{h['name']}】 =====")
        print_slow(f"身份：{h['race']} · {h['role']} | Lv.{h.get('level',1)}")
        print_slow(f"性格：{h['personality']}")
        print_slow(f"故乡：{h['hometown']}")
        print_slow(f"HP: {h['current_hp']}/{hmax}  MP: {h['current_mp']}/{h['base_mp']}  ATK:{hatk} DEF:{hdef}")
        print_slow(f"好感度：{aff} | 关系：{stage}")
        print_slow(f"羁绊效果：{h['buff_desc']}")
        print_slow(f"状态：{'✅队伍中' if h.get('in_team') else '🏕️营地待命'}")
        print_slow("1.对话  2.赠送礼物  3.约会  4.换装  5.装备  6.邀请入队/离队  7.告白  0.返回")
        opt = input(">>> ")
        if opt == "1": talk_heroine(hid)
        elif opt == "2": gift_heroine(hid)
        elif opt == "3": date_heroine(hid)
        elif opt == "4": dress_heroine(hid)
        elif opt == "5": equip_heroine(hid)
        elif opt == "6": toggle_heroine_team(hid)
        elif opt == "7": confess_heroine(hid)
        elif opt == "0": return
        else: print_slow("无效选项！")

def talk_heroine(hid):
    h = player["heroines"][hid]
    aff = player["affection"].get(hid, 0)
    if aff < 30: pool = h["dialog_low"]
    elif aff < 60: pool = h["dialog_mid"]
    else: pool = h["dialog_high"]
    print_slow(f"\n{h['name']}：{random.choice(pool)}")
    player["affection"][hid] = aff + 3
    print_slow(f"（{h['name']}好感度 +3，当前 {player['affection'][hid]}）")
    input("回车返回")

def gift_heroine(hid):
    h = player["heroines"][hid]
    gifts = [(i, it) for i, it in enumerate(player["inventory"]) if it.get("type") == "gift"]
    if not gifts:
        print_slow("背包里没有礼物！可到道具商店购买鲜花、甜点等礼物。")
        input("回车返回"); return
    print_slow(f"\n===== 赠送礼物给 {h['name']} =====")
    for n, (_, it) in enumerate(gifts):
        fav = " ★最喜欢" if it.get("key") == h["fav_gift"] else ""
        print_slow(f"{n+1}. {it['name']}（好感+{it.get('affection',0)}）{fav}")
    print_slow("0. 返回")
    s = input(">>> ")
    if not s.isdigit() or int(s) == 0: return
    si = int(s) - 1
    if si < 0 or si >= len(gifts): print_slow("序号无效！"); return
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
    h = player["heroines"][hid]
    date_options = [
        ("森林散步", 0, 5), ("湖畔赏景", 50, 10),
        ("豪华晚餐", 150, 18), ("星空赏月", 200, 25),
    ]
    print_slow(f"\n===== 与 {h['name']} 约会 =====")
    for n, (name, cost, val) in enumerate(date_options):
        print_slow(f"{n+1}. {name}（{cost}金币，+{val}好感）")
    print_slow("0. 返回")
    s = input(">>> ")
    if not s.isdigit() or int(s) == 0: return
    si = int(s) - 1
    if si < 0 or si >= len(date_options): print_slow("序号无效！"); return
    name, cost, val = date_options[si]
    if player["gold"] < cost: print_slow("金币不足！"); input("回车返回"); return
    player["gold"] -= cost
    player["affection"][hid] += val
    event = random.choice(h["date_events"])
    print_slow(f"\n你们来到{name}……")
    print_slow(f"{event}")
    print_slow(f"（{h['name']}好感度 +{val}，当前 {player['affection'][hid]}）")
    input("回车返回")

def dress_heroine(hid):
    h = player["heroines"][hid]
    if not player["owned_clothes"]:
        print_slow("你还没有任何服装！"); input("回车返回"); return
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
    if not sel.lstrip("-").isdigit(): return
    n = int(sel)
    if n == -1: return
    if n == 0:
        player["wearing"][hid] = None
        print_slow(f"{h['name']}脱下了服装。"); input("回车返回"); return
    if 1 <= n <= len(player["owned_clothes"]):
        cid = player["owned_clothes"][n-1]
        player["wearing"][hid] = cid
        player["affection"][hid] += 2
        print_slow(f"✅{h['name']}穿上了【{clothes_data[cid]['name']}】，好感度+2！")
    input("回车返回")

def equip_heroine(hid):
    h = player["heroines"][hid]
    if not h.get("in_team"):
        print_slow("女主还没加入队伍，无法装备战斗物品！")
        input("回车返回"); return
    print_slow(f"\n===== 为 {h['name']} 装备 =====")
    w = h["equip"]["weapon"]["name"] if h["equip"]["weapon"] else "无"
    a = h["equip"]["armor"]["name"] if h["equip"]["armor"] else "无"
    print_slow(f"当前：武器 {w} | 防具 {a}")
    print_slow("1.装备武器  2.装备防具  3.卸下武器  4.卸下防具  0.返回")
    opt = input(">>> ")
    def pick(slot, itype, label):
        cs = [(i, it) for i, it in enumerate(player["inventory"]) if it["type"] == itype]
        if not cs: print_slow(f"背包中没有{label}！"); return
        for n, (_, it) in enumerate(cs): print_slow(f"{n+1}. {it['name']} | {it['desc']}")
        s = input(">>> ")
        if not s.isdigit() or int(s) == 0: return
        ci = int(s) - 1
        if 0 <= ci < len(cs):
            real_i, gear = cs[ci]
            if h["equip"][slot]: player["inventory"].append(h["equip"][slot])
            h["equip"][slot] = gear; player["inventory"].pop(real_i)
            print_slow(f"✅{h['name']}装备了【{gear['name']}】！")
    if opt == "1": pick("weapon", "weapon", "武器")
    elif opt == "2": pick("armor", "armor", "防具")
    elif opt == "3":
        if h["equip"]["weapon"]:
            player["inventory"].append(h["equip"]["weapon"]); h["equip"]["weapon"] = None
            print_slow("卸下了武器。")
    elif opt == "4":
        if h["equip"]["armor"]:
            player["inventory"].append(h["equip"]["armor"]); h["equip"]["armor"] = None
            print_slow("卸下了防具。")
    input("回车返回")

def toggle_heroine_team(hid):
    h = player["heroines"][hid]
    aff = player["affection"].get(hid, 0)
    if h.get("in_team"):
        h["in_team"] = False
        print_slow(f"{h['name']}回到营地待命。")
    else:
        if aff < 30:
            print_slow(f"{h['name']}对你还不够信任（好感{aff}/30），先提升好感吧。")
        else:
            h["in_team"] = True
            h["current_hp"] = h["base_hp"]; h["current_mp"] = h["base_mp"]
            print_slow(f"💗{h['name']}加入了你的队伍！")
    input("回车返回")

def confess_heroine(hid):
    h = player["heroines"][hid]
    if player.get("heroine_confess", {}).get(hid):
        print_slow(f"你和{h['name']}已经是恋人了，感情十分甜蜜。")
        input("回车返回"); return
    aff = player["affection"].get(hid, 0)
    if aff < 100:
        print_slow(f"{h['name']}的好感度还不足以告白（需要100，当前{aff}）。")
        input("回车返回"); return
    print_slow(f"\n你鼓起勇气，向{h['name']}告白……")
    print_slow(f"{h['name']}：{h['confess_line']}")
    player["heroine_confess"][hid] = True
    print_slow(f"💕{h['name']}接受了你的告白，你们成为了恋人！")
    input("回车返回")

# ===================== 伙伴装备 =====================
def equip_companion():
    if not player["team"]:
        print_slow("❌队伍中没有伙伴！"); input("回车返回"); return
    print_slow("\n===== 🛡️ 为伙伴装备 =====")
    team_list = list(player["team"])
    for idx, cid in enumerate(team_list):
        comp = player["companions"][cid]
        w = comp["equip"]["weapon"]["name"] if comp["equip"]["weapon"] else "无"
        a = comp["equip"]["armor"]["name"] if comp["equip"]["armor"] else "无"
        print_slow(f"{idx+1}. {comp['name']} (Lv.{comp.get('level',1)}) | 武器：{w} | 防具：{a}")
    print_slow("0. 返回")
    sel = input(">>> ")
    if not sel.isdigit() or int(sel) == 0: return
    si = int(sel) - 1
    if si < 0 or si >= len(team_list): print_slow("序号无效！"); input("回车返回"); return
    cid = team_list[si]; comp = player["companions"][cid]
    print_slow(f"\n为【{comp['name']}】更换装备：1.武器 2.防具 3.卸武 4.卸甲 0.返回")
    opt = input(">>> ")
    def pick(slot, itype, label):
        cs = [(i, it) for i, it in enumerate(player["inventory"]) if it["type"] == itype]
        if not cs: print_slow(f"背包中没有{label}！"); return
        for n, (_, it) in enumerate(cs): print_slow(f"{n+1}. {it['name']} | {it['desc']}")
        s = input(">>> ")
        if not s.isdigit() or int(s) == 0: return
        ci = int(s) - 1
        if 0 <= ci < len(cs):
            real_i, gear = cs[ci]
            if comp["equip"][slot]: player["inventory"].append(comp["equip"][slot])
            comp["equip"][slot] = gear; player["inventory"].pop(real_i)
            print_slow(f"✅{comp['name']}装备了【{gear['name']}】！")
    if opt == "1": pick("weapon", "weapon", "武器")
    elif opt == "2": pick("armor", "armor", "防具")
    elif opt == "3":
        if comp["equip"]["weapon"]:
            player["inventory"].append(comp["equip"]["weapon"]); comp["equip"]["weapon"] = None
            print_slow("卸下了武器。")
    elif opt == "4":
        if comp["equip"]["armor"]:
            player["inventory"].append(comp["equip"]["armor"]); comp["equip"]["armor"] = None
            print_slow("卸下了防具。")
    input("回车返回")

# ===================== 角色状态面板 =====================
def status_panel():
    atk, df, maxhp = calc_total_stats()
    print_slow("\n===== 📊 角色状态 =====")
    print_slow(f"【主角】{player['name']}  Lv.{player.get('level',1)}")
    print_slow(f"经验：{player.get('exp',0)} / {player.get('next_exp',100)}")
    print_slow(f"HP：{player['hp']}/{maxhp}   MP：{player['mp']}/{player['max_mp']}")
    print_slow(f"攻击：{atk}   防御：{df}   金币：{player['gold']}")
    w = player["equip"]["weapon"]["name"] if player["equip"]["weapon"] else "无"
    a = player["equip"]["armor"]["name"] if player["equip"]["armor"] else "无"
    cloth = player["wearing"].get("player")
    cn = clothes_data[cloth]["name"] if cloth else "无"
    print_slow(f"武器：{w} | 防具：{a} | 服装：{cn}")
    print_slow("\n【女主羁绊】")
    for hid, h in player["heroines"].items():
        aff = player["affection"].get(hid, 0)
        hmax, _, _ = calc_heroine_stats(hid)
        team = "✅队伍中" if h.get("in_team") else "🏕️营地"
        print_slow(f"◆ {h['name']} Lv.{h.get('level',1)} | HP:{h['current_hp']}/{hmax} | 好感:{aff} | {affection_stage(hid, aff)} | {team}")
        print_slow(f"    羁绊：{h['buff_desc']}")
    print_slow("\n【伙伴队伍】")
    if not player["team"]: print_slow("（暂无伙伴）")
    for cid in player["team"]:
        comp = player["companions"][cid]
        cmax, catk, cdef = calc_companion_stats(cid)
        w = comp["equip"]["weapon"]["name"] if comp["equip"]["weapon"] else "无"
        a = comp["equip"]["armor"]["name"] if comp["equip"]["armor"] else "无"
        print_slow(f"◆ {comp['name']} Lv.{comp.get('level',1)} | HP:{comp['current_hp']}/{cmax} | ATK:{catk} DEF:{cdef} | 好感:{comp['affection']}")
    input("\n回车返回")

# ===================== 道具商店 =====================
def item_shop():
    print_slow("\n===== 🛒道具商店 =====")
    for item_key, item in shop_item_data.items():
        print_slow(f"{item_key}: {item['name']} | {item['desc']} | {item['price']}金币")
    print_slow("输入物品ID购买，0离开")
    buy_key = input(">>> ")
    if buy_key == "0": return
    if buy_key in shop_item_data:
        buy_item = shop_item_data[buy_key]
        if player["gold"] >= buy_item["price"]:
            player["gold"] -= buy_item["price"]
            player["inventory"].append(buy_item.copy())
            print_slow(f"✅购买成功：{buy_item['name']}！")
        else: print_slow("❌金币不足！")
    else: print_slow("物品ID不存在！")

# ===================== 托伦锻造 =====================
def forge_system():
    if "toren" not in player["team"]:
        print_slow("❌托伦必须在队伍中才能开启锻造！"); input(); return
    print_slow("\n===== 🔨托伦锻造工坊 =====")
    print_slow("1.铁剑（铁矿石x2）\n2.皮甲（铁矿石x1）\n3.钢剑（钢锭x2）\n4.锁子甲（钢锭x2）\n0 返回")
    opt = input(">>> ")
    iron_count = sum(1 for x in player["inventory"] if x["name"] == "铁矿石")
    steel_count = sum(1 for x in player["inventory"] if x["name"] == "钢锭")
    print_slow(f"背包矿石：铁矿石 {iron_count} | 钢锭 {steel_count}")
    craft_item = None; ci = 0; cs = 0
    if opt == "1": craft_item = shop_item_data["iron_sword"].copy(); ci = 2
    elif opt == "2": craft_item = shop_item_data["leather_armor"].copy(); ci = 1
    elif opt == "3": craft_item = shop_item_data["steel_sword"].copy(); cs = 2
    elif opt == "4": craft_item = shop_item_data["chain_armor"].copy(); cs = 2
    elif opt == "0": return
    else: print_slow("无效选项"); return
    if iron_count >= ci and steel_count >= cs:
        for _ in range(ci):
            for idx, item in enumerate(player["inventory"]):
                if item["name"] == "铁矿石": player["inventory"].pop(idx); break
        for _ in range(cs):
            for idx, item in enumerate(player["inventory"]):
                if item["name"] == "钢锭": player["inventory"].pop(idx); break
        player["inventory"].append(craft_item)
        print_slow(f"✅锻造成功！托伦打造出【{craft_item['name']}】！")
    else: print_slow("材料不足，无法锻造！")
    input("回车返回")

# ===================== NPC系统 =====================
def _npc_action(npc_id, npc):
    action = npc.get("action")
    if not action: return
    if action == "shop": item_shop(); return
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
    if action in ("bless_heal","bless_mp","bless_def","bless_all","heal_team"):
        player.setdefault("npc_once", {})
        if player["npc_once"].get(npc_id):
            print_slow(f"（{npc['name']}的帮助只能生效一次。）"); return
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
            player["hp"] = calc_total_stats()[2]; player["mp"] = player["max_mp"]
            player["base_attack"] += 3
            print_slow("🐉龙族长老赐予龙之祝福：HP/MP回满，攻击力永久+3！")
        elif action == "heal_team":
            player["hp"] = calc_total_stats()[2]; player["mp"] = player["max_mp"]
            for cid in player["companions"]:
                comp = player["companions"][cid]
                chp, _, _ = calc_companion_stats(cid)
                comp["current_hp"] = chp; comp["current_mp"] = comp["base_mp"]
            for hid, h in player["heroines"].items():
                hh, _, _ = calc_heroine_stats(hid)
                h["current_hp"] = hh; h["current_mp"] = h["base_mp"]
            print_slow("✨亡灵牧师施展圣光，全队（含女主）HP/MP恢复！")

def talk_npc():
    sid = player["location"]
    avail = [nid for nid, npc in npc_data.items() if npc.get("scene") == sid]
    if not avail:
        print_slow("❌这里没有可以互动的NPC！"); input(); return
    print_slow(f"\n===== 👥 【{scene_data[sid]['name']}】可以互动的人 =====")
    for i, nid in enumerate(avail):
        print_slow(f"{i+1}. {npc_data[nid]['name']}")
    print_slow("0. 返回")
    sel = input(">>> ")
    if not sel.isdigit() or int(sel) == 0: return
    si = int(sel) - 1
    if si < 0 or si >= len(avail): print_slow("序号无效！"); return
    npc_id = avail[si]; npc = npc_data[npc_id]
    print_slow(f"\n【{npc['name']}】")
    if npc_id == "elder" and player["moonflower_done"]:
        dialog = npc.get("dialog_after_moonflower", npc["dialog"])
    elif npc_id == "hunter" and player["ruin_unlock"]:
        dialog = npc.get("dialog_after_ruin", npc["dialog"])
    elif npc_id == "merchant" and player["gold"] > 1000:
        dialog = npc.get("dialog_rich", npc["dialog"])
    else: dialog = npc["dialog"]
    for line in dialog:
        print_slow(f"> {line}"); time.sleep(0.6)
    if "npc_affection" not in player: player["npc_affection"] = {}
    player["npc_affection"][npc_id] = player["npc_affection"].get(npc_id, 0) + 2
    print_slow(f"（{npc['name']}对你的好感度 +2，当前 {player['npc_affection'][npc_id]}）")
    if npc.get("once"):
        if npc.get("gift_item"):
            gk = npc["gift_item"]
            if gk in shop_item_data and not player.setdefault("npc_gift_got", {}).get(npc_id):
                player["inventory"].append(shop_item_data[gk].copy())
                player["npc_gift_got"][npc_id] = True
                print_slow(f"🎁{npc['name']}赠送了你【{shop_item_data[gk]['name']}】！")
        if npc.get("reward_gold") and not player.setdefault("npc_gift_got", {}).get(npc_id + "_gold"):
            player["gold"] += npc["reward_gold"]; player["npc_gift_got"][npc_id + "_gold"] = True
            print_slow(f"💰获得 {npc['reward_gold']} 金币！")
    _npc_action(npc_id, npc)
    if npc_id == "elder" and not player["quest_moonflower"] and not player["moonflower_done"]:
        print_slow("\n是否接受月光花支线任务？1接受，2拒绝")
        if input(">>> ") == "1":
            player["quest_moonflower"] = True
            print_slow("📜接取支线任务【月光花净化泉水】！")
    input("\n按回车返回")

# ===================== 修改器 =====================
def cheat_mod():
    print_slow("\n===== 🛠️内置修改器 =====")
    print_slow("1.获得全部商店道具\n2.获得全部服装\n3.金币+99999\n4.主角HP/MP回满，属性拉满")
    print_slow("5.解锁全部场景\n6.添加任务道具\n7.全部伙伴好感度+50\n8.三位女主好感度+100")
    print_slow("9.全部NPC好感度+100\n10.所有伙伴立即加入队伍\n11.主角等级+5\n12.女主全部加入队伍\n0 返回")
    opt = input(">>> ")
    if opt == "1":
        for k, v in shop_item_data.items(): player["inventory"].append(v.copy())
        print_slow("✅全部道具加入背包！")
    elif opt == "2":
        for cid in clothes_data:
            if cid not in player["owned_clothes"]: player["owned_clothes"].append(cid)
        print_slow("✅全部服装入库！")
    elif opt == "3": player["gold"] += 99999; print_slow(f"✅金币+99999，当前 {player['gold']}")
    elif opt == "4":
        player["max_hp"] = 999; player["hp"] = 999; player["max_mp"] = 999; player["mp"] = 999
        player["base_attack"] = 99; player["base_defense"] = 99
        print_slow("✅主角属性拉满！")
    elif opt == "5":
        for k in ("cave_unlock","ruin_unlock","snow_unlock","harbor_unlock","graveyard_unlock","dragon_unlock"):
            player[k] = True
        print_slow("✅所有场景解锁！")
    elif opt == "6":
        player["inventory"].append({"name":"古老钥匙","desc":"洞穴大门钥匙","type":"quest"})
        player["inventory"].append({"name":"优质铁矿石","desc":"托伦任务需要的矿石","type":"quest"})
        player["have_iron_ore"] = True; player["has_key"] = True
        print_slow("✅任务道具添加！")
    elif opt == "7":
        for cid, comp in player["companions"].items(): comp["affection"] += 50
        print_slow("✅伙伴好感+50！")
    elif opt == "8":
        for k in player["affection"]: player["affection"][k] += 100
        print_slow(f"✅女主好感+100！{player['affection']}")
    elif opt == "9":
        for k in player["npc_affection"]: player["npc_affection"][k] += 100
        print_slow(f"✅NPC好感+100！{player['npc_affection']}")
    elif opt == "10":
        for cid, comp in player["companions"].items():
            comp["recruited"] = True
            if cid not in player["team"]: player["team"].append(cid)
        print_slow("✅全部伙伴入队！")
    elif opt == "11":
        for _ in range(5):
            player["level"] += 1; player["max_hp"] += 15; player["max_mp"] += 8
            player["base_attack"] += 3; player["base_defense"] += 2
            player["next_exp"] = int(player["next_exp"] * 1.5)
        player["hp"] = player["max_hp"]; player["mp"] = player["max_mp"]
        print_slow(f"✅主角 Lv.{player['level']}")
    elif opt == "12":
        for hid, h in player["heroines"].items():
            h["in_team"] = True
            if player["affection"].get(hid, 0) < 30: player["affection"][hid] = 30
        print_slow("✅女主全部加入队伍！")
    else: print_slow("无效选项")
    input("回车返回")

# ===================== 场景移动 =====================
def move_scene():
    print_slow("\n===== 🗺️场景移动 =====")
    scene_map_key = {"1":"forest_entrance","2":"village","3":"cave","4":"ruin","5":"snow","6":"harbor","7":"graveyard","8":"dragon_unlock"}
    for num, sid in scene_map_key.items():
        s = scene_data[sid]; unlock_tag = "✅已解锁"
        if sid == "cave" and not player["cave_unlock"]: unlock_tag = "🔒未解锁"
        elif sid == "ruin" and not player["ruin_unlock"]: unlock_tag = "🔒未解锁"
        elif sid == "snow" and not player["snow_unlock"]: unlock_tag = "🔒未解锁"
        elif sid == "harbor" and not player["harbor_unlock"]: unlock_tag = "🔒未解锁"
        elif sid == "graveyard" and not player["graveyard_unlock"]: unlock_tag = "🔒未解锁"
        elif sid == "dragon_unlock" and not player["dragon_unlock"]: unlock_tag = "🔒未解锁"
        print_slow(f"{num}. {s['name']} | {unlock_tag}")
    print_slow("输入编号切换场景，0返回")
    opt = input(">>> ")
    if opt == "0": return
    if opt not in scene_map_key: print_slow("无效编号"); return
    target = scene_map_key[opt]
    locks = {"cave":"cave_unlock","ruin":"ruin_unlock","snow":"snow_unlock","harbor":"harbor_unlock","graveyard":"graveyard_unlock","dragon_unlock":"dragon_unlock"}
    if target in locks and not player[locks[target]]:
        print_slow("❌该区域尚未解锁！"); return
    player["location"] = target
    print_slow(f"✅你来到了【{scene_data[target]['name']}】：{scene_data[target]['desc']}")

# ===================== 存档 =====================
def save_game():
    with open("save.json","w",encoding="utf-8") as f:
        json.dump(player, f, ensure_ascii=False, indent=2)
    print_slow("💾存档成功！")

def load_game():
    if not os.path.exists("save.json"): print_slow("❌没有找到存档文件！"); return
    with open("save.json","r",encoding="utf-8") as f: loaded = json.load(f)
    def fill(base, src):
        for k in base:
            if k not in src: src[k] = base[k]
            if isinstance(base[k], dict) and isinstance(src.get(k), dict): fill(base[k], src[k])
    fill(player, loaded)
    for cid, comp in loaded["companions"].items():
        comp.setdefault("current_hp", comp["base_hp"]); comp.setdefault("current_mp", comp["base_mp"])
        comp.setdefault("level", 1); comp.setdefault("exp", 0)
        comp.setdefault("recruited", False); comp.setdefault("affection", 0)
        comp.setdefault("equip", {"weapon":None,"armor":None})
    for hid, h in loaded.get("heroines", {}).items():
        h.setdefault("level", 1); h.setdefault("exp", 0)
        h.setdefault("current_hp", h["base_hp"]); h.setdefault("current_mp", h["base_mp"])
        h.setdefault("in_team", False); h.setdefault("met", True)
        h.setdefault("equip", {"weapon":None,"armor":None})
    loaded.setdefault("heroine_confess", {"lina":False,"ella":False,"sella":False})
    loaded.setdefault("npc_once", {}); loaded.setdefault("npc_gift_got", {})
    loaded.setdefault("npc_affection", {"elder":0,"hunter":0,"merchant":0})
    player.clear(); player.update(loaded)
    print_slow("📂读档成功！")

# ===================== 战斗系统 =====================
def battle(monster_id):
    m = monsters[monster_id]
    monster_hp = m["hp"]
    print_slow(f"\n【战斗开始！敌人：{m['name']}】")
    participated = []
    while True:
        player_atk, player_def, player_maxhp = calc_total_stats()
        defending = False
        print(f"\n===== 战斗状态 =====")
        print(f"{m['name']} HP:{monster_hp}")
        print(f"【{player['name']}】Lv.{player.get('level',1)} HP:{player['hp']}/{player_maxhp} MP:{player['mp']}/{player['max_mp']} 攻击:{player_atk} 防御:{player_def}")
        for cid in player["team"]:
            comp = player["companions"][cid]
            chp, catk, cdef = calc_companion_stats(cid)
            st = "【倒地】" if comp["current_hp"] <= 0 else ""
            print(f"【{comp['name']}】{st} HP:{comp['current_hp']}/{chp} MP:{comp['current_mp']}/{comp['base_mp']} ATK:{catk} DEF:{cdef}")
        for hid, h in player["heroines"].items():
            if h.get("in_team"):
                hh, hatk, hdef = calc_heroine_stats(hid)
                st = "【倒地】" if h["current_hp"] <= 0 else ""
                print(f"💗【{h['name']}】{st} HP:{h['current_hp']}/{hh} MP:{h['current_mp']}/{h['base_mp']} ATK:{hatk} DEF:{hdef}")
        print("\n1.主角攻击  2.背包  3.逃跑  4.全队进攻  5.主角技能  6.伙伴技能  7.防御  8.道具  9.女主技能")
        choice = input(">>> ")
        if choice == "1":
            damage = max(1, player_atk - random.randint(0, 3))
            monster_hp -= damage
            print_slow(f"你发起攻击，造成 {damage} 点伤害！")
        elif choice == "5":
            print_slow("\n===== 主角技能 =====")
            for sid in player["skills"]:
                sk = skill_data[sid]
                print_slow(f"{sid} | {sk['name']} MP:{sk['mp_cost']} | {sk['desc']}")
            sk_id = input("输入技能ID，0取消 >>> ")
            if sk_id == "0": continue
            if sk_id not in skill_data or sk_id not in player["skills"]:
                print_slow("技能不存在！"); continue
            sk = skill_data[sk_id]
            if player["mp"] < sk["mp_cost"]: print_slow("魔力不足！"); continue
            player["mp"] -= sk["mp_cost"]
            if "damage" in sk:
                monster_hp -= sk["damage"]
                print_slow(f"✨释放【{sk['name']}】！造成 {sk['damage']} 伤害！")
            if "heal" in sk:
                heal_amt = sk["heal"] + player["affection"].get("ella", 0) // 10
                player["hp"] = min(player_maxhp, player["hp"] + heal_amt)
                print_slow(f"✨释放【{sk['name']}】！恢复 {heal_amt} 生命！")
        elif choice == "6":
            alive_team = [cid for cid in player["team"] if player["companions"][cid]["current_hp"] > 0]
            if not alive_team: print_slow("队伍伙伴全部倒地！"); continue
            for i, cid in enumerate(alive_team): print_slow(f"{i+1}. {player['companions'][cid]['name']}")
            s = input("输入序号，0取消 >>> ")
            if not s.isdigit() or int(s) == 0: continue
            si = int(s) - 1
            if si < 0 or si >= len(alive_team): continue
            cid = alive_team[si]; comp = player["companions"][cid]
            sk = companion_skill_data[comp["skill"]]
            if comp["current_mp"] < sk["mp_cost"]: print_slow(f"{comp['name']}魔力不足！"); continue
            comp["current_mp"] -= sk["mp_cost"]
            print_slow(f"✨{comp['name']}释放【{sk['name']}】！")
            if "damage" in sk:
                monster_hp -= sk["damage"]; print_slow(f"造成 {sk['damage']} 伤害！")
            if "heal" in sk:
                ht = random.choice(alive_team); hc = player["companions"][ht]
                hmax, _, _ = calc_companion_stats(ht)
                hc["current_hp"] = min(hmax, hc["current_hp"] + sk["heal"])
                print_slow(f"恢复{hc['name']}{sk['heal']}血量！")
            if cid not in participated: participated.append(cid)
        elif choice == "9":
            alive_h = [hid for hid, h in player["heroines"].items() if h.get("in_team") and h["current_hp"] > 0]
            if not alive_h: print_slow("没有可行动的女主！"); continue
            for i, hid in enumerate(alive_h): print_slow(f"{i+1}. {player['heroines'][hid]['name']}")
            s = input("选女主序号，0取消 >>> ")
            if not s.isdigit() or int(s) == 0: continue
            hi = int(s) - 1
            if hi < 0 or hi >= len(alive_h): continue
            hid = alive_h[hi]; h = player["heroines"][hid]
            sk = heroine_skill_data[h["skill"]]
            if h["current_mp"] < sk["mp_cost"]: print_slow(f"{h['name']}魔力不足！"); continue
            h["current_mp"] -= sk["mp_cost"]
            print_slow(f"💗{h['name']}释放【{sk['name']}】！")
            if "damage" in sk:
                dmg = sk["damage"] + h["level"] * 2
                monster_hp -= dmg; print_slow(f"造成 {dmg} 伤害！")
            if "heal" in sk:
                hmax, _, _ = calc_heroine_stats(hid)
                h["current_hp"] = min(hmax, h["current_hp"] + sk["heal"])
                for cid in player["team"]:
                    c = player["companions"][cid]
                    cmax, _, _ = calc_companion_stats(cid)
                    if c["current_hp"] > 0:
                        c["current_hp"] = min(cmax, c["current_hp"] + sk["heal"]//2)
                if player["hp"] > 0:
                    player["hp"] = min(player_maxhp, player["hp"] + sk["heal"]//2)
                print_slow(f"全队恢复生命！")
        elif choice == "4":
            print_slow("=== 队友协同进攻 ===")
            for cid in player["team"]:
                comp = player["companions"][cid]
                if comp["current_hp"] <= 0: continue
                _, catk, _ = calc_companion_stats(cid)
                dmg = max(1, catk - random.randint(0, 2))
                monster_hp -= dmg
                print_slow(f"{comp['name']}出手，造成{dmg}伤害！")
                if cid not in participated: participated.append(cid)
            for hid, h in player["heroines"].items():
                if not h.get("in_team") or h["current_hp"] <= 0: continue
                _, hatk, _ = calc_heroine_stats(hid)
                dmg = max(1, hatk - random.randint(0, 2))
                monster_hp -= dmg
                print_slow(f"💗{h['name']}出手，造成{dmg}伤害！")
        elif choice == "2":
            inventory_page(); continue
        elif choice == "3":
            if random.random() > 0.5: print_slow("逃跑成功！"); return False
            print_slow("逃跑失败！")
        elif choice == "7":
            defending = True
            regen = max(3, player["max_mp"] // 10)
            player["mp"] = min(player["max_mp"], player["mp"] + regen)
            print_slow(f"防御姿态，恢复 {regen} 魔力（本回合伤害减半）")
        elif choice == "8":
            usable = [(i, it) for i, it in enumerate(player["inventory"]) if it["type"] == "consume"]
            if not usable: print_slow("没有可用消耗品！"); continue
            for n, (_, it) in enumerate(usable): print_slow(f"{n+1}. {it['name']} | {it['desc']}")
            s = input("选序号，0取消 >>> ")
            if not s.isdigit() or int(s) == 0: continue
            si = int(s) - 1
            if si < 0 or si >= len(usable): continue
            real_idx, use_item = usable[si]
            targets = ["player"] + [c for c in player["team"] if player["companions"][c]["current_hp"] > 0] + \
                      ["H:"+hid for hid, h in player["heroines"].items() if h.get("in_team") and h["current_hp"] > 0]
            for n, t in enumerate(targets):
                if t == "player": print_slow(f"{n+1}. 主角 HP:{player['hp']}")
                elif t.startswith("H:"):
                    h = player["heroines"][t[2:]]; print_slow(f"{n+1}. 💗{h['name']} HP:{h['current_hp']}")
                else:
                    c = player["companions"][t]; print_slow(f"{n+1}. {c['name']} HP:{c['current_hp']}")
            ts = input(">>> ")
            if not ts.isdigit(): continue
            ti = int(ts) - 1
            if ti < 0 or ti >= len(targets): continue
            t = targets[ti]
            if t == "player":
                if "hp" in use_item:
                    hv = use_item["hp"] + player["affection"].get("lina", 0) // 10
                    player["hp"] = min(player_maxhp, player["hp"] + hv)
                if "mp" in use_item:
                    player["mp"] = min(player["max_mp"], player["mp"] + use_item["mp"])
            elif t.startswith("H:"):
                h = player["heroines"][t[2:]]
                hmax, _, _ = calc_heroine_stats(t[2:])
                if "hp" in use_item: h["current_hp"] = min(hmax, h["current_hp"] + use_item["hp"])
                if "mp" in use_item: h["current_mp"] = min(h["base_mp"], h["current_mp"] + use_item["mp"])
            else:
                comp = player["companions"][t]; cmax, _, _ = calc_companion_stats(t)
                if "hp" in use_item: comp["current_hp"] = min(cmax, comp["current_hp"] + use_item["hp"])
                if "mp" in use_item: comp["current_mp"] = min(comp["base_mp"], comp["current_mp"] + use_item["mp"])
            print_slow("使用成功！"); player["inventory"].pop(real_idx)
        else: print_slow("无效输入"); continue

        # 女主自动回合（未手动指定的女主）
        for hid, h in player["heroines"].items():
            if not h.get("in_team") or h["current_hp"] <= 0: continue
            sk = heroine_skill_data[h["skill"]]
            if h["current_mp"] >= sk["mp_cost"] and random.random() < 0.3:
                h["current_mp"] -= sk["mp_cost"]
                if "damage" in sk:
                    dmg = sk["damage"] + h["level"] * 2
                    monster_hp -= dmg
                    print_slow(f"💗{h['name']}自动释放【{sk['name']}】！{dmg}伤害！")
                elif "heal" in sk:
                    hh, _, _ = calc_heroine_stats(hid)
                    h["current_hp"] = min(hh, h["current_hp"] + sk["heal"])
                    if player["hp"] > 0: player["hp"] = min(player_maxhp, player["hp"] + sk["heal"]//3)
                    print_slow(f"💗{h['name']}自动咏唱，全队恢复少量生命。")
            else:
                _, hatk, _ = calc_heroine_stats(hid)
                dmg = max(1, hatk - random.randint(0, 2))
                monster_hp -= dmg
                print_slow(f"💗{h['name']}自动出手，造成 {dmg} 伤害。")

        # 怪物死亡
        if monster_hp <= 0:
            print_slow(f"你击败了{m['name']}！获得{m['reward_gold']}金币！")
            player["gold"] += m["reward_gold"]
            exp_gain = m.get("exp", max(5, m["hp"] // 3))
            gain_exp(exp_gain)
            for cid in player["team"]: gain_companion_exp(cid, max(3, exp_gain // 2))
            for hid, h in player["heroines"].items():
                if h.get("in_team"): gain_heroine_exp(hid, max(3, exp_gain // 2))
            dk = random.choice(m["drop_table"])
            if dk is not None:
                di = shop_item_data[dk].copy(); player["inventory"].append(di)
                print_slow(f"🎁掉落：{di['name']}！")
            if monster_id == "demon": player["game_over"] = True
            for cid in participated: player["companions"][cid]["affection"] += 3
            return True

        # 怪物回合
        targets = ["player"]
        for cid in player["team"]:
            if player["companions"][cid]["current_hp"] > 0: targets.append(cid)
        for hid, h in player["heroines"].items():
            if h.get("in_team") and h["current_hp"] > 0: targets.append("H:"+hid)
        target = random.choice(targets)
        if target == "player":
            raw = max(1, m["attack"] - player_def)
            dmg = max(1, raw // 2) if defending else raw
            player["hp"] -= dmg
            print_slow(f"\n{m['name']}攻击你，造成{dmg}伤害！")
            if player["hp"] <= 0:
                print_slow("你被打倒了...游戏结束")
                player["game_over"] = True; return False
        elif target.startswith("H:"):
            hid = target[2:]; h = player["heroines"][hid]
            _, _, hdef = calc_heroine_stats(hid)
            dmg = max(1, m["attack"] - hdef)
            h["current_hp"] -= dmg
            print_slow(f"\n{m['name']}攻击{h['name']}，造成{dmg}伤害！")
            if h["current_hp"] <= 0:
                h["current_hp"] = 0
                print_slow(f"{h['name']}倒地了！")
        else:
            comp = player["companions"][target]
            _, _, cdef = calc_companion_stats(target)
            dmg = max(1, m["attack"] - cdef)
            comp["current_hp"] -= dmg
            print_slow(f"\n{m['name']}攻击{comp['name']}，造成{dmg}伤害！")
            if comp["current_hp"] <= 0:
                comp["current_hp"] = 0
                print_slow(f"{comp['name']}倒地了！")

# ===================== 探索场景 =====================
def explore_scene():
    sid = player["location"]; s = scene_data[sid]
    print_slow(f"\n=====探索【{s['name']}】=====")
    print_slow(s["desc"])
    if sid == "forest_entrance" and player["quest_moonflower"] and random.random() < 0.4:
        player["moonflower_count"] += 1
        print_slow(f"🌸你找到了月光花！当前收集 {player['moonflower_count']}/3")
    if sid == "cave" and not player["have_iron_ore"]:
        print_slow("你在洞穴深处找到了一块珍贵铁矿石！")
        player["have_iron_ore"] = True
        player["inventory"].append({"name":"优质铁矿石","desc":"托伦任务需要的矿石","type":"quest"})
    if sid == "forest_entrance" and player["has_key"] and not player["cave_unlock"]:
        print_slow("你拿出古老钥匙，幽暗洞穴解锁！")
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
def main():
    print_slow("===== 奇幻文字RPG【女主养成完整版】 =====")
    player["name"] = input("请输入你的冒险者名字：")
    player["inventory"].append({"name":"古老钥匙","desc":"洞穴大门钥匙","type":"quest"})
    player["has_key"] = True
    while not player["game_over"]:
        check_quest_complete()
        sid = player["location"]; scene_name = scene_data[sid]["name"]
        print_slow(f"\n===== 主菜单【当前位置:{scene_name} | Lv.{player['level']}】 =====")
        print_slow("1.探索场景  2.背包  3.服装店  4.营地休息  5.任务日志  6.伙伴对话")
        print_slow("7.场景移动  8.保存游戏  9.读取游戏  10.NPC对话  11.道具商店")
        print_slow("12.托伦锻造工坊  13.内置修改器  14.更换服装  15.伙伴装备  16.角色状态")
        print_slow("17.💕女主养成  0.退出游戏")
        opt = input(">>> ")
        if opt == "1": explore_scene()
        elif opt == "2": inventory_page()
        elif opt == "3": clothing_shop()
        elif opt == "4": camp_rest()
        elif opt == "5": quest_log()
        elif opt == "6":
            print_slow("\n=====选择伙伴对话=====")
            print_slow("1.托伦 2.薇诺 3.莫尔 4.菲雅 5.卡伦 6.露露 7.瑟恩 8.希尔")
            print_slow("9.格罗特 10.米娅 11.泽克斯 12.诺拉 13.德雷克 0返回")
            sel = input(">>> ")
            cmap = {"1":"toren","2":"vino","3":"mor","4":"fia","5":"karen","6":"lulu","7":"thern","8":"hill","9":"grot","10":"mia","11":"zex","12":"nora","13":"drake"}
            if sel in cmap: talk_companion(cmap[sel])
        elif opt == "7": move_scene()
        elif opt == "8": save_game()
        elif opt == "9": load_game()
        elif opt == "10": talk_npc()
        elif opt == "11": item_shop()
        elif opt == "12": forge_system()
        elif opt == "13": cheat_mod()
        elif opt == "14": wear_clothes()
        elif opt == "15": equip_companion()
        elif opt == "16": status_panel()
        elif opt == "17": heroine_menu()
        elif opt == "0": print_slow("再见冒险者！"); break
        else: print_slow("无效选项！")
    if player["game_over"]:
        print_slow("\n游戏结束！恭喜击败魔王，拯救这片大陆！")

if __name__ == "__main__":
    main()