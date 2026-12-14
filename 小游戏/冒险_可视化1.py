# -*- coding: utf-8 -*-
"""
奇幻文字RPG - 可视化版（Tkinter）
运行：python rpg_gui.py

更新说明：
1. 修复了原版若干 bug（战斗界面崩溃、逃跑误判胜利、礼物偏好失效等）
2. 所有界面（主界面日志、各种弹窗）均支持鼠标滚轮滚动
3. 新增滚动容器 ScrollFrame，统一处理 Windows / macOS / Linux 滚轮事件
"""
import tkinter as tk
from tkinter import messagebox
import random, json, os

# ============================================================
#                      一、数据定义
# ============================================================
COMPANION_DEF = {
    "toren": {"name":"托伦","race":"矮人","role":"锻造师","base_hp":70,"base_atk":12,"base_def":10,"base_mp":40,"skill":"forge_strike","recruit_quest":"cave_iron","recruited":False,"affection":0,"level":1,"exp":0},
    "vino":  {"name":"薇诺","race":"半兽人","role":"斥候","base_hp":65,"base_atk":14,"base_def":6,"base_mp":30,"skill":"quick_shot","recruit_quest":"forest_hunt","recruited":False,"affection":0,"level":1,"exp":0},
    "mor":   {"name":"莫尔","race":"亡灵","role":"死灵学者","base_hp":55,"base_atk":16,"base_def":4,"base_mp":60,"skill":"shadow_bolt","recruit_quest":"ghost_library","recruited":False,"affection":0,"level":1,"exp":0},
    "fia":   {"name":"菲雅","race":"海精灵","role":"水系法师","base_hp":50,"base_atk":18,"base_def":3,"base_mp":70,"skill":"water_spike","recruit_quest":"river_spirit","recruited":False,"affection":0,"level":1,"exp":0},
    "karen": {"name":"卡伦","race":"龙裔","role":"战士","base_hp":90,"base_atk":20,"base_def":12,"base_mp":35,"skill":"dragon_fury","recruit_quest":"dragon_egg","recruited":False,"affection":0,"level":1,"exp":0},
    "lulu":  {"name":"露露","race":"半身人","role":"盗贼","base_hp":45,"base_atk":13,"base_def":5,"base_mp":45,"skill":"backstab","recruit_quest":"treasure_box","recruited":False,"affection":0,"level":1,"exp":0},
    "thern": {"name":"瑟恩","race":"树人","role":"德鲁伊","base_hp":95,"base_atk":11,"base_def":14,"base_mp":55,"skill":"nature_heal","recruit_quest":"save_tree","recruited":False,"affection":0,"level":1,"exp":0},
    "hill":  {"name":"希尔","race":"暗夜精灵","role":"刺客","base_hp":48,"base_atk":22,"base_def":4,"base_mp":40,"skill":"shadow_slash","recruit_quest":"night_assassin","recruited":False,"affection":0,"level":1,"exp":0},
    "grot":  {"name":"格罗特","race":"巨人","role":"守护者","base_hp":130,"base_atk":16,"base_def":18,"base_mp":25,"skill":"ground_slam","recruit_quest":"giant_trap","recruited":False,"affection":0,"level":1,"exp":0},
    "mia":   {"name":"米娅","race":"翼人","role":"弓手","base_hp":52,"base_atk":19,"base_def":5,"base_mp":35,"skill":"sky_arrow","recruit_quest":"sky_bird","recruited":False,"affection":0,"level":1,"exp":0},
    "zex":   {"name":"泽克斯","race":"恶魔","role":"契约者","base_hp":60,"base_atk":21,"base_def":6,"base_mp":65,"skill":"demon_fire","recruit_quest":"demon_pact","recruited":False,"affection":0,"level":1,"exp":0},
    "nora":  {"name":"诺拉","race":"天使","role":"圣疗师","base_hp":58,"base_atk":10,"base_def":7,"base_mp":75,"skill":"holy_heal","recruit_quest":"holy_trial","recruited":False,"affection":0,"level":1,"exp":0},
    "drake": {"name":"德雷克","race":"远古龙族","role":"龙法师","base_hp":160,"base_atk":28,"base_def":15,"base_mp":90,"skill":"dragon_breath","recruit_quest":"dragon_peace","recruited":False,"affection":0,"level":1,"exp":0},
}
COMPANION_SKILLS = {
    "forge_strike":{"name":"锻铁重击","mp":12,"damage":22},
    "quick_shot":{"name":"速射","mp":8,"damage":16},
    "shadow_bolt":{"name":"暗影弹","mp":14,"damage":24},
    "water_spike":{"name":"水之尖刺","mp":16,"damage":26},
    "dragon_fury":{"name":"龙怒斩","mp":15,"damage":28},
    "backstab":{"name":"背刺","mp":10,"damage":30},
    "nature_heal":{"name":"自然治愈","mp":18,"heal":35},
    "shadow_slash":{"name":"暗影斩","mp":11,"damage":24},
    "ground_slam":{"name":"大地震击","mp":14,"damage":25},
    "sky_arrow":{"name":"天箭","mp":10,"damage":20},
    "demon_fire":{"name":"地狱火","mp":17,"damage":27},
    "holy_heal":{"name":"神圣治愈","mp":20,"heal":40},
    "dragon_breath":{"name":"龙息","mp":25,"damage":35},
}
HEROINE_DEF = {
    "lina": {"name":"莉娜","role":"青梅竹马·料理师","race":"人类","base_hp":75,"base_atk":14,"base_def":7,"base_mp":40,"level":1,"exp":0,"in_team":False,"skill":"lina_slash","fav":"sweet_cake",
             "buff_desc":"使用道具时恢复量+好感/10",
             "lines":{"low":["今天也要好好吃饭呀。","你回来啦！"],"mid":["看到你平安归来，我就放心了。","我做了新的甜点。"],"high":["你的梦想，就是我的梦想。","我一直陪着你。"]}},
    "ella": {"name":"艾拉","role":"精灵·草药师","race":"精灵","base_hp":60,"base_atk":20,"base_def":4,"base_mp":70,"level":1,"exp":0,"in_team":False,"skill":"ella_heal","fav":"moonlight_flower",
             "buff_desc":"治愈术效果+好感/10",
             "lines":{"low":["你的伤要好好处理。","森林的草药能疗伤。"],"mid":["和你旅行，我看见了不一样的风景。","月光花在满月会发光。"],"high":["我总会不自觉想起你。","这里就是我的归宿。"]}},
    "sella": {"name":"塞拉","role":"女骑士","race":"人类","base_hp":90,"base_atk":22,"base_def":12,"base_mp":30,"level":1,"exp":0,"in_team":False,"skill":"sella_strike","fav":"practice_sword",
             "buff_desc":"主角攻击+好感/20",
             "lines":{"low":["要切磋剑术吗？","把后背交给我。"],"mid":["你的成长我看在眼里。","并肩作战很安心。"],"high":["我的剑，愿为你而挥。","陪你走到最后。"]}},
}
HEROINE_SKILLS = {
    "lina_slash":{"name":"家园斩","mp":12,"damage":28},
    "ella_heal":{"name":"月华治愈","mp":18,"heal":45},
    "sella_strike":{"name":"骑士誓约斩","mp":15,"damage":35},
}
MONSTERS = {
    "slime":{"name":"史莱姆","hp":30,"attack":8,"gold":20,"exp":10,"drop":["potion_hp",None]},
    "wolf":{"name":"野狼","hp":50,"attack":12,"gold":35,"exp":18,"drop":["potion_hp","leather_armor",None]},
    "mushroom":{"name":"毒蘑菇怪","hp":40,"attack":10,"gold":28,"exp":14,"drop":["potion_hp","potion_mp"]},
    "forest_spider":{"name":"森林蜘蛛","hp":45,"attack":13,"gold":32,"exp":16,"drop":["frost_dagger",None]},
    "goblin":{"name":"哥布林","hp":45,"attack":10,"gold":30,"exp":15,"drop":["iron_sword","potion_mp"]},
    "cave_bat":{"name":"洞穴蝙蝠","hp":35,"attack":14,"gold":26,"exp":13,"drop":["potion_mp",None]},
    "stone_golem":{"name":"石魔像","hp":90,"attack":16,"gold":70,"exp":35,"drop":["iron_armor","iron_ore"]},
    "mine_worm":{"name":"矿洞蠕虫","hp":70,"attack":15,"gold":55,"exp":28,"drop":["iron_ore","steel_ingot"]},
    "skeleton":{"name":"骷髅兵","hp":65,"attack":17,"gold":50,"exp":26,"drop":["bronze_sword",None]},
    "ghost":{"name":"幽魂","hp":55,"attack":19,"gold":60,"exp":30,"drop":["shadow_knife","potion_mp"]},
    "ruin_guard":{"name":"遗迹守卫","hp":110,"attack":20,"gold":95,"exp":45,"drop":["plate_armor","steel_ingot"]},
    "curse_mage":{"name":"诅咒法师","hp":75,"attack":24,"gold":90,"exp":42,"drop":["mage_robe","elven_bow"]},
    "snow_wolf":{"name":"雪狼","hp":85,"attack":20,"gold":75,"exp":36,"drop":["leather_armor",None]},
    "frost_troll":{"name":"冰霜巨魔","hp":140,"attack":26,"gold":130,"exp":60,"drop":["ice_staff","plate_armor"]},
    "snow_yeti":{"name":"雪怪","hp":120,"attack":22,"gold":110,"exp":50,"drop":["chain_armor","big_hp_potion"]},
    "ice_element":{"name":"冰元素","hp":95,"attack":28,"gold":120,"exp":55,"drop":["frost_dagger","big_mp_potion"]},
    "pirate":{"name":"海盗","hp":80,"attack":21,"gold":85,"exp":38,"drop":["bronze_sword","potion_hp"]},
    "sea_serpent":{"name":"海蛇","hp":130,"attack":25,"gold":140,"exp":62,"drop":["wind_spear","big_hp_potion"]},
    "crab_monster":{"name":"巨蟹怪","hp":150,"attack":18,"gold":120,"exp":55,"drop":["plate_armor","steel_ingot"]},
    "zombie":{"name":"僵尸","hp":100,"attack":22,"gold":90,"exp":42,"drop":["blood_axe","potion_hp"]},
    "wraith":{"name":"怨灵","hp":85,"attack":26,"gold":110,"exp":50,"drop":["shadow_cloak","big_mp_potion"]},
    "bone_mage":{"name":"骸骨法师","hp":105,"attack":30,"gold":140,"exp":65,"drop":["void_scythe","big_mp_potion"]},
    "death_herald":{"name":"死神使者","hp":200,"attack":34,"gold":220,"exp":100,"drop":["abyss_dagger","abyss_armor"]},
    "hell_hound":{"name":"地狱犬","hp":150,"attack":32,"gold":160,"exp":80,"drop":["blood_axe","big_hp_potion"]},
    "dragon_guard":{"name":"龙裔卫兵","hp":180,"attack":36,"gold":200,"exp":95,"drop":["titan_greatsword","titan_armor"]},
    "black_dragon":{"name":"黑龙","hp":260,"attack":40,"gold":320,"exp":150,"drop":["dragon_axe","dragon_scale_armor"]},
    "demon":{"name":"魔王","hp":500,"attack":50,"gold":9999,"exp":999,"drop":["celestial_blade","celestial_armor","super_hp_potion"]},
}
CLOTHES = {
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
ITEMS = {
    "potion_hp":{"name":"红药水","desc":"恢复30HP","type":"consume","hp":30,"price":30},
    "potion_mp":{"name":"蓝药水","desc":"恢复25MP","type":"consume","mp":25,"price":40},
    "big_hp_potion":{"name":"大生命药剂","desc":"恢复60HP","type":"consume","hp":60,"price":70},
    "big_mp_potion":{"name":"大魔力药剂","desc":"恢复50MP","type":"consume","mp":50,"price":80},
    "super_hp_potion":{"name":"超级生命药","desc":"恢复150HP","type":"consume","hp":150,"price":180},
    "super_mp_potion":{"name":"超级魔力药","desc":"恢复120MP","type":"consume","mp":120,"price":200},
    "iron_sword":{"name":"铁剑","desc":"攻击+8","type":"weapon","atk":8,"price":120},
    "bronze_sword":{"name":"青铜剑","desc":"攻击+11","type":"weapon","atk":11,"price":180},
    "steel_sword":{"name":"钢剑","desc":"攻击+14","type":"weapon","atk":14,"price":300},
    "frost_dagger":{"name":"寒冰匕首","desc":"攻击+16","type":"weapon","atk":16,"price":420},
    "elven_bow":{"name":"精灵长弓","desc":"攻击+18","type":"weapon","atk":18,"price":480},
    "shadow_knife":{"name":"暗影短刃","desc":"攻击+19","type":"weapon","atk":19,"price":520},
    "ice_staff":{"name":"寒冰法杖","desc":"攻击+20","type":"weapon","atk":20,"price":560},
    "flame_blade":{"name":"烈焰长剑","desc":"攻击+22","type":"weapon","atk":22,"price":650},
    "wind_spear":{"name":"疾风长枪","desc":"攻击+23","type":"weapon","atk":23,"price":700},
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
    "flower_bouquet":{"name":"鲜花束","desc":"赠女主+10好感","type":"gift","aff":10,"price":50},
    "sweet_cake":{"name":"甜点蛋糕","desc":"赠莉娜+18好感","type":"gift","aff":12,"price":80},
    "moonlight_flower":{"name":"月光花束","desc":"赠艾拉+22好感","type":"gift","aff":15,"price":100},
    "practice_sword":{"name":"精制短剑","desc":"赠塞拉+30好感","type":"gift","aff":20,"price":200},
    "gem_pendant":{"name":"宝石吊坠","desc":"赠女主+25好感","type":"gift","aff":25,"price":300},
    "music_box":{"name":"八音盒","desc":"赠女主+35好感","type":"gift","aff":35,"price":500},
    "dragon_scale_necklace":{"name":"龙鳞项链","desc":"赠女主+50好感","type":"gift","aff":50,"price":800},
    "iron_ore":{"name":"铁矿石","desc":"锻造材料","type":"material","price":40},
    "steel_ingot":{"name":"钢锭","desc":"高级锻造材料","type":"material","price":120},
}
SCENES = {
    "forest_entrance":{"name":"森林入口","desc":"茂密森林的入口，鸟兽声响此起彼伏。","monsters":["slime","wolf","mushroom","forest_spider"]},
    "village":{"name":"冒险者村庄","desc":"宁静的小村庄，有商店和友善的居民。","monsters":[]},
    "cave":{"name":"幽暗洞穴","desc":"黑漆漆的矿洞，藏着矿石与危险。","monsters":["goblin","cave_bat","stone_golem","mine_worm"]},
    "ruin":{"name":"古老遗迹","desc":"破碎的古代神殿，封印着秘密。","monsters":["skeleton","ghost","ruin_guard","curse_mage"]},
    "snow":{"name":"雪原","desc":"冰天雪地的北方荒原。","monsters":["snow_wolf","frost_troll","snow_yeti","ice_element"]},
    "harbor":{"name":"港湾","desc":"渔船停靠的港口，海风咸湿。","monsters":["pirate","sea_serpent","crab_monster"]},
    "graveyard":{"name":"墓园","desc":"寂静墓地，亡灵徘徊。","monsters":["zombie","wraith","bone_mage","death_herald"]},
    "dragon_unlock":{"name":"龙域","desc":"巨龙栖息之地，魔王的据点。","monsters":["hell_hound","dragon_guard","black_dragon","demon"]},
}
SCENE_UNLOCK_KEY = {
    "cave":"cave_unlock","ruin":"ruin_unlock","snow":"snow_unlock",
    "harbor":"harbor_unlock","graveyard":"graveyard_unlock","dragon_unlock":"dragon_unlock"
}
NPCS = {
    "forest_entrance":[
        {"id":"herbalist","name":"采药人","dialog":["月光花长在小溪旁，会散发银光。","小心毒蘑菇怪。"]},
        {"id":"tree_spirit","name":"树之精灵","dialog":["森林能听见你的脚步。","愿自然的祝福与你同在。"],"action":"heal"},
    ],
    "village":[
        {"id":"elder","name":"村长","dialog":["欢迎来到冒险者村庄！","帮我收集3朵月光花净化泉水吧。"],"action":"quest_moonflower"},
        {"id":"hunter","name":"老猎人","dialog":["森林里野狼很多，小心。","听说遗迹藏着宝物。"],"action":"unlock_ruin"},
        {"id":"merchant","name":"旅行商人","dialog":["我出售各种药品和装备。","去道具商店看看吧。"],"action":"shop"},
        {"id":"baker","name":"面包师","dialog":["刚出炉的面包，香气扑鼻！","给，这是刚烤好的。"],"gift":"potion_hp"},
    ],
    "cave":[
        {"id":"miner","name":"矿工","dialog":["这里的矿石品质不错。","小心石魔像。"]},
        {"id":"mysterious_merchant","name":"神秘商人","dialog":["在洞穴摆摊，生意清静。","要买点什么吗？"],"action":"shop"},
    ],
    "ruin":[
        {"id":"archaeologist","name":"考古学家","dialog":["这座遗迹属于失落文明。","北方的雪原埋着更多真相。"],"action":"unlock_snow"},
        {"id":"ghost_scholar","name":"幽灵学者","dialog":["我死后仍在探索这里。","我可以为你恢复魔力。"],"action":"heal"},
    ],
    "snow":[
        {"id":"snow_hunter","name":"雪原猎人","dialog":["冰霜巨魔在雪山深处。","东边是港湾。"],"action":"unlock_harbor"},
        {"id":"ice_merchant","name":"冰晶商人","dialog":["要不要看看我的货物？"],"action":"shop"},
    ],
    "harbor":[
        {"id":"captain","name":"老船长","dialog":["我年轻时远航过许多地方。","港湾南边是墓园。"],"action":"unlock_graveyard"},
        {"id":"sea_merchant","name":"海上商人","dialog":["我从海外带回稀有货物。"],"action":"shop"},
    ],
    "graveyard":[
        {"id":"gravekeeper","name":"守墓人","dialog":["请保持肃静。","击败墓园深处的邪恶，龙域之路就会显现。"],"action":"unlock_dragon"},
        {"id":"undead_priest","name":"亡灵牧师","dialog":["愿圣光与你同在。","我可以帮你们治疗。"],"action":"heal"},
    ],
    "dragon_unlock":[
        {"id":"dragon_elder","name":"龙族长老","dialog":["年轻的勇者，你终于来了。","击败黑龙与魔王，还大陆以和平。"],"action":"bless"},
    ],
}

# ============================================================
#                      二、通用工具（滚轮支持）
# ============================================================
def make_item(key):
    """从 ITEMS 生成一份带 key 的物品副本（供礼物偏好等判断使用）"""
    it = dict(ITEMS[key])
    it["key"] = key
    return it


def item_key_of(item):
    """反向查找物品对应的 key"""
    if not isinstance(item, dict):
        return None
    if "key" in item:
        return item["key"]
    for k, v in ITEMS.items():
        if v["name"] == item.get("name"):
            return k
    return None


def _wheel_delta(event):
    """把不同平台的滚轮事件换算成统一方向：-1 上滚 / +1 下滚"""
    num = getattr(event, "num", 0)
    if num == 4:
        return -1
    if num == 5:
        return 1
    d = getattr(event, "delta", 0)
    if d == 0:
        return 0
    return -1 if d > 0 else 1


def bind_wheel(widget, scroll_canvas, step=3):
    """给控件绑定滚轮事件，滚动指定 canvas"""
    def on_wheel(event):
        delta = _wheel_delta(event)
        if delta == 0:
            return
        try:
            scroll_canvas.yview_scroll(delta * step, "units")
        except tk.TclError:
            pass
    for seq in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
        try:
            widget.bind(seq, on_wheel, add="+")
        except tk.TclError:
            pass


def bind_listbox_wheel(lb):
    """给 Listbox 绑定滚轮"""
    def on_wheel(event):
        delta = _wheel_delta(event)
        if delta == 0:
            return
        try:
            lb.yview_scroll(delta, "units")
        except tk.TclError:
            pass
    for seq in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
        try:
            lb.bind(seq, on_wheel, add="+")
        except tk.TclError:
            pass


class ScrollFrame(tk.Frame):
    """可滚动容器，内容请添加到 self.inner"""
    def __init__(self, parent, bg="#1e1e2e"):
        super().__init__(parent, bg=bg)
        self.canvas = tk.Canvas(self, bg=bg, highlightthickness=0, bd=0)
        self.vsb = tk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.vsb.set)
        self.vsb.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.inner = tk.Frame(self.canvas, bg=bg)
        self._win = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")

        self.inner.bind("<Configure>", self._on_inner)
        self.canvas.bind("<Configure>", self._on_canvas)

    def _on_inner(self, _event=None):
        try:
            self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        except tk.TclError:
            pass

    def _on_canvas(self, event):
        try:
            self.canvas.itemconfigure(self._win, width=event.width)
        except tk.TclError:
            pass


# ============================================================
#                      三、游戏状态
# ============================================================
def new_game_state(name):
    state = {
        "name": name,
        "level": 1, "exp": 0, "next_exp": 100,
        "hp": 100, "max_hp": 100, "mp": 50, "max_mp": 50,
        "base_attack": 15, "base_defense": 5, "gold": 500,
        "inventory": [], "location": "forest_entrance",
        "has_key": True, "game_over": False,
        "quest_moonflower": False, "moonflower_count": 0, "moonflower_done": False,
        "quest_list": [],
        "affection": {"lina":0,"ella":0,"sella":0},
        "heroine_confess": {"lina":False,"ella":False,"sella":False},
        "companions": {k: dict(v) for k,v in COMPANION_DEF.items()},
        "heroines": {k: dict(v) for k,v in HEROINE_DEF.items()},
        "team": [],
        "owned_clothes": [],
        "wearing": {"player":None,"lina":None,"ella":None,"sella":None},
        "equip": {"weapon":None,"armor":None},
        "skills": ["power_strike","heal"],
        "cave_unlock": False, "ruin_unlock": False, "snow_unlock": False,
        "harbor_unlock": False, "graveyard_unlock": False, "dragon_unlock": False,
        "have_iron_ore": False,
    }
    for cid, c in state["companions"].items():
        c["current_hp"] = c["base_hp"]; c["current_mp"] = c["base_mp"]
        c["equip"] = {"weapon":None,"armor":None}
    for hid, h in state["heroines"].items():
        h["current_hp"] = h["base_hp"]; h["current_mp"] = h["base_mp"]
        h["equip"] = {"weapon":None,"armor":None}
    state["inventory"].append({"name":"古老钥匙","desc":"洞穴大门钥匙","type":"quest"})
    return state


# ============================================================
#                      四、Tkinter UI
# ============================================================
class RPGApp:
    def __init__(self, root):
        self.root = root
        self.root.title("奇幻文字RPG - 可视化版")
        self.root.geometry("1020x740")
        self.root.minsize(900, 640)
        self.root.configure(bg="#1e1e2e")
        self.state = None
        self.in_battle = False
        self.battle = None
        self._build_start_screen()

    # ---------------- 开始界面 ----------------
    def _build_start_screen(self):
        self.in_battle = False
        self._clear()
        frame = tk.Frame(self.root, bg="#1e1e2e")
        frame.pack(expand=True)
        tk.Label(frame, text="奇幻文字RPG", font=("微软雅黑", 40, "bold"),
                 fg="#f5c542", bg="#1e1e2e").pack(pady=40)
        tk.Label(frame, text="请输入冒险者名字：", font=("微软雅黑", 14),
                 fg="#ffffff", bg="#1e1e2e").pack(pady=10)
        self.name_entry = tk.Entry(frame, font=("微软雅黑", 16), width=20, justify="center")
        self.name_entry.pack(pady=5)
        self.name_entry.insert(0, "冒险者")
        tk.Button(frame, text="开始冒险", font=("微软雅黑", 16, "bold"),
                  bg="#4a90d9", fg="white", activebackground="#357abd",
                  width=15, command=self._start_game).pack(pady=20)
        tk.Button(frame, text="读取存档", font=("微软雅黑", 12),
                  bg="#666", fg="white", width=15,
                  command=self._load_and_start).pack(pady=5)

    def _start_game(self):
        name = self.name_entry.get().strip() or "冒险者"
        self.state = new_game_state(name)
        self._build_main_ui()
        self.log(f"欢迎你，{name}！你的冒险开始了。")

    def _load_and_start(self):
        if not os.path.exists("save.json"):
            messagebox.showwarning("无存档", "没有找到 save.json 存档文件")
            return
        try:
            with open("save.json", "r", encoding="utf-8") as f:
                self.state = json.load(f)
            base = new_game_state(self.state.get("name", "冒险者"))

            def fill(a, b):
                for k in a:
                    if k not in b:
                        b[k] = a[k]
                    elif isinstance(a[k], dict) and isinstance(b[k], dict):
                        fill(a[k], b[k])
            fill(base, self.state)
            self._build_main_ui()
            self.log("📂 读取存档成功！")
        except Exception as e:
            messagebox.showerror("读档失败", str(e))

    def _clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    # ---------------- 主界面 ----------------
    def _build_main_ui(self):
        self.in_battle = False
        self._clear()

        top = tk.Frame(self.root, bg="#2a2a3e", height=80)
        top.pack(fill="x")
        top.pack_propagate(False)

        self.lbl_name = tk.Label(top, text="", font=("微软雅黑",13,"bold"),
                                 fg="#f5c542", bg="#2a2a3e")
        self.lbl_name.pack(side="left", padx=12)
        self.lbl_loc = tk.Label(top, text="", font=("微软雅黑",12),
                                fg="#9ad4ff", bg="#2a2a3e")
        self.lbl_loc.pack(side="left", padx=12)

        right = tk.Frame(top, bg="#2a2a3e")
        right.pack(side="right", padx=12)
        self.hp_bar = self._make_bar(right, "HP", "#e74c3c")
        self.mp_bar = self._make_bar(right, "MP", "#3498db")
        self.lbl_gold = tk.Label(right, text="💰 0", font=("微软雅黑",12,"bold"),
                                 fg="#f5c542", bg="#2a2a3e")
        self.lbl_gold.pack(side="left", padx=8)

        middle = tk.Frame(self.root, bg="#1e1e2e")
        middle.pack(fill="both", expand=True, padx=10, pady=8)

        self.scene_title = tk.Label(middle, text="", font=("微软雅黑",18,"bold"),
                                    fg="#f5c542", bg="#1e1e2e", anchor="w")
        self.scene_title.pack(fill="x")
        self.scene_desc = tk.Label(middle, text="", font=("微软雅黑",12),
                                   fg="#cccccc", bg="#1e1e2e", anchor="w",
                                   wraplength=960, justify="left")
        self.scene_desc.pack(fill="x", pady=(2,10))

        log_frame = tk.Frame(middle, bg="#1e1e2e")
        log_frame.pack(fill="both", expand=True)
        self.log_text = tk.Text(log_frame, bg="#12121c", fg="#e0e0e0",
                                font=("Consolas",11), wrap="word",
                                relief="flat", padx=8, pady=6)
        sb = tk.Scrollbar(log_frame, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=sb.set, state="disabled")
        sb.pack(side="right", fill="y")
        self.log_text.pack(side="left", fill="both", expand=True)
        # 日志区域滚轮支持
        bind_wheel(self.log_text, self.log_text)

        bottom = tk.Frame(self.root, bg="#2a2a3e")
        bottom.pack(fill="x", pady=4)
        btn_data = [
            ("探索", self.action_explore),
            ("背包", self.action_inventory),
            ("商店", self.action_shop),
            ("服装店", self.action_cloth_shop),
            ("伙伴", self.action_companions),
            ("女主", self.action_heroines),
            ("场景", self.action_move),
            ("NPC", self.action_npc),
            ("任务", self.action_quests),
            ("休息", self.action_rest),
            ("装备", self.action_equip),
            ("状态", self.action_status),
            ("锻造", self.action_forge),
            ("换装", self.action_wear_cloth),
            ("修改器", self.action_cheat),
            ("存档", self.action_save),
            ("读档", self.action_load),
            ("退出", self.action_quit),
        ]
        for i, (text, cmd) in enumerate(btn_data):
            b = tk.Button(bottom, text=text, width=8, font=("微软雅黑",10,"bold"),
                          bg="#3a3a52", fg="white", activebackground="#5a5a7a",
                          relief="flat", pady=4, command=cmd)
            b.grid(row=i//9, column=i%9, padx=3, pady=3, sticky="ew")
        for c in range(9):
            bottom.columnconfigure(c, weight=1)

        self.refresh_status()

    def _make_bar(self, parent, label, color):
        f = tk.Frame(parent, bg="#2a2a3e")
        f.pack(side="left", padx=6)
        tk.Label(f, text=label, fg=color, bg="#2a2a3e",
                 font=("微软雅黑",11,"bold")).pack(side="left")
        cv = tk.Canvas(f, width=120, height=16, bg="#1a1a28", highlightthickness=0)
        cv.pack(side="left", padx=4)
        bar = cv.create_rectangle(0,0,0,16, fill=color, outline="")
        txt = cv.create_text(60,8, text="", fill="white", font=("微软雅黑",9,"bold"))
        return {"cv":cv, "bar":bar, "txt":txt, "color":color}

    def _update_bar(self, bar, cur, mx):
        ratio = max(0.0, min(1.0, cur / max(mx, 1)))
        w = int(120 * ratio)
        try:
            bar["cv"].coords(bar["bar"], 0, 0, w, 16)
            bar["cv"].itemconfigure(bar["txt"], text=f"{max(0,cur)}/{mx}")
        except tk.TclError:
            pass

    def refresh_status(self):
        s = self.state
        if s is None:
            return
        atk, df, mh = self.calc_total_stats()

        if self.in_battle:
            # 战斗界面只需刷新顶部状态
            try:
                self.lbl_name.config(text=f"🧙 {s['name']}  Lv.{s['level']}")
                self.lbl_loc.config(text=f"📍 {SCENES[s['location']]['name']}")
                self._update_bar(self.hp_bar, s["hp"], mh)
                self._update_bar(self.mp_bar, s["mp"], s["max_mp"])
            except (tk.TclError, AttributeError):
                pass
            return

        try:
            self.lbl_name.config(text=f"🧙 {s['name']}  Lv.{s['level']}")
            exp_str = f"经验 {s['exp']}/{s['next_exp']}  |  攻击 {atk}  防御 {df}"
            self.lbl_loc.config(text=f"📍 {SCENES[s['location']]['name']}    {exp_str}")
            self._update_bar(self.hp_bar, s["hp"], mh)
            self._update_bar(self.mp_bar, s["mp"], s["max_mp"])
            self.lbl_gold.config(text=f"💰 {s['gold']}")
            self.scene_title.config(text=f"【{SCENES[s['location']]['name']}】")
            self.scene_desc.config(text=SCENES[s['location']]['desc'])
        except (tk.TclError, AttributeError):
            pass

    def log(self, msg):
        try:
            self.log_text.configure(state="normal")
            self.log_text.insert("end", msg + "\n")
            self.log_text.see("end")
            self.log_text.configure(state="disabled")
        except (tk.TclError, AttributeError):
            pass

    # ---------------- 属性计算 ----------------
    def calc_total_stats(self):
        s = self.state
        atk = s["base_attack"]; df = s["base_defense"]; mh = s["max_hp"]
        if s["equip"].get("weapon"):
            atk += s["equip"]["weapon"].get("atk", 0)
        if s["equip"].get("armor"):
            df += s["equip"]["armor"].get("def", 0)
        cl = s["wearing"].get("player")
        if cl and cl in CLOTHES:
            b = CLOTHES[cl]["bonus"]
            atk += b.get("atk", 0); df += b.get("def", 0)
        atk += s["affection"].get("sella", 0) // 20
        return atk, df, mh

    def calc_comp_stats(self, cid):
        c = self.state["companions"][cid]
        atk = c["base_atk"]; df = c["base_def"]; mh = c["base_hp"]
        eq = c.get("equip") or {}
        if eq.get("weapon"): atk += eq["weapon"].get("atk", 0)
        if eq.get("armor"): df += eq["armor"].get("def", 0)
        return mh, atk, df

    def calc_heroine_stats(self, hid):
        h = self.state["heroines"][hid]
        atk = h["base_atk"]; df = h["base_def"]; mh = h["base_hp"]
        eq = h.get("equip") or {}
        if eq.get("weapon"): atk += eq["weapon"].get("atk", 0)
        if eq.get("armor"): df += eq["armor"].get("def", 0)
        cl = self.state["wearing"].get(hid)
        if cl and cl in CLOTHES:
            b = CLOTHES[cl]["bonus"]
            atk += b.get("atk", 0); df += b.get("def", 0)
        return mh, atk, df

    # ==================== 基础动作 ====================
    def action_explore(self):
        s = self.state
        if s["game_over"]:
            return
        loc = s["location"]

        if loc == "forest_entrance" and s["quest_moonflower"] and s["moonflower_count"] < 3:
            if random.random() < 0.5:
                s["moonflower_count"] += 1
                self.log(f"🌸 你找到了月光花！({s['moonflower_count']}/3)")
                if s["moonflower_count"] >= 3:
                    s["moonflower_done"] = True
                    s["quest_moonflower"] = False
                    self.log("🎉 月光花任务完成，泉水被净化！")
                self.refresh_status()
                return

        if loc == "cave" and not s["have_iron_ore"]:
            s["have_iron_ore"] = True
            s["inventory"].append({"name":"优质铁矿石","desc":"托伦任务需要的矿石","type":"quest"})
            self.log("⛏️ 你在洞穴深处找到了优质铁矿石！")

        mons = SCENES[loc]["monsters"]
        if mons and random.random() < 0.55:
            mid = random.choice(mons)
            self.log(f"⚠️ 遭遇 {MONSTERS[mid]['name']}！")
            self.start_battle(mid)
            return
        self.log("四处搜寻，没有发现危险。")

    def action_rest(self):
        s = self.state
        _, _, mh = self.calc_total_stats()
        s["hp"] = mh
        s["mp"] = s["max_mp"]
        for cid, c in s["companions"].items():
            chp, _, _ = self.calc_comp_stats(cid)
            c["current_hp"] = chp
            c["current_mp"] = c["base_mp"]
        for hid, h in s["heroines"].items():
            hhp, _, _ = self.calc_heroine_stats(hid)
            h["current_hp"] = hhp
            h["current_mp"] = h["base_mp"]
        self.log("⛺ 全队休息，HP/MP已回满！")
        self.refresh_status()

    def action_save(self):
        try:
            with open("save.json", "w", encoding="utf-8") as f:
                json.dump(self.state, f, ensure_ascii=False, indent=2)
            self.log("💾 存档成功 → save.json")
        except Exception as e:
            messagebox.showerror("存档失败", str(e))

    def action_load(self):
        if not os.path.exists("save.json"):
            messagebox.showwarning("无存档", "没有找到 save.json")
            return
        try:
            with open("save.json", "r", encoding="utf-8") as f:
                self.state = json.load(f)
            base = new_game_state(self.state.get("name", "冒险者"))

            def fill(a, b):
                for k in a:
                    if k not in b:
                        b[k] = a[k]
                    elif isinstance(a[k], dict) and isinstance(b[k], dict):
                        fill(a[k], b[k])
            fill(base, self.state)
            self._build_main_ui()
            self.log("📂 读档成功！")
        except Exception as e:
            messagebox.showerror("读档失败", str(e))

    def action_quit(self):
        if messagebox.askyesno("退出", "确定要退出吗？"):
            self.root.quit()

    # ==================== 弹窗工具 ====================
    def _popup(self, title, w, h, scroll=True):
        """创建居中弹窗。scroll=True 时返回 (窗口, 可滚动内容容器)"""
        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry(f"{w}x{h}")
        win.configure(bg="#1e1e2e")
        win.transient(self.root)
        try:
            win.grab_set()
        except tk.TclError:
            pass

        self.root.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() - w) // 2
        y = self.root.winfo_y() + (self.root.winfo_height() - h) // 2
        win.geometry(f"+{max(0,x)}+{max(0,y)}")

        if not scroll:
            return win, win

        sf = ScrollFrame(win, bg="#1e1e2e")
        sf.pack(fill="both", expand=True)
        # 让滚轮在整个弹窗范围内生效
        bind_wheel(win, sf.canvas)
        bind_wheel(sf.canvas, sf.canvas)
        bind_wheel(sf.inner, sf.canvas)
        return win, sf.inner

    # ==================== 场景移动 ====================
    def action_move(self):
        win, body = self._popup("场景移动", 480, 480)
        s = self.state
        for sid, sc in SCENES.items():
            locked = sid in SCENE_UNLOCK_KEY and not s.get(SCENE_UNLOCK_KEY[sid], False)
            tag = "🔒" if locked else "✅"
            txt = f"{tag} {sc['name']}  —— {sc['desc'][:18]}..."
            tk.Button(body, text=txt, anchor="w", font=("微软雅黑",11),
                      bg="#3a3a52" if not locked else "#555", fg="white",
                      state="normal" if not locked else "disabled",
                      relief="flat", activebackground="#5a5a7a",
                      command=lambda _sid=sid, _w=win: self._go_scene(_sid, _w)
                      ).pack(fill="x", padx=10, pady=4)

    def _go_scene(self, sid, win):
        self.state["location"] = sid
        win.destroy()
        self.log(f"🚶 你来到了【{SCENES[sid]['name']}】")
        self.refresh_status()

    # ==================== 背包 ====================
    def action_inventory(self):
        win, body = self._popup("背包", 560, 580, scroll=False)
        s = self.state
        if not s["inventory"]:
            tk.Label(body, text="背包空空如也", font=("微软雅黑",12),
                     fg="#999", bg="#1e1e2e").pack(pady=20)
            return

        wrap = tk.Frame(body, bg="#1e1e2e")
        wrap.pack(fill="both", expand=True, padx=10, pady=10)

        listbox = tk.Listbox(wrap, bg="#12121c", fg="#e0e0e0", font=("Consolas",11),
                             selectbackground="#4a90d9", relief="flat",
                             activestyle="none")
        sb = tk.Scrollbar(wrap, command=listbox.yview)
        listbox.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        listbox.pack(side="left", fill="both", expand=True)
        bind_listbox_wheel(listbox)

        for it in s["inventory"]:
            listbox.insert("end", f"[{it.get('type','?')}] {it['name']} — {it.get('desc','')}")

        btnf = tk.Frame(body, bg="#1e1e2e")
        btnf.pack(fill="x", padx=10, pady=6)

        def use_item():
            sel = listbox.curselection()
            if not sel:
                return
            idx = sel[0]
            it = s["inventory"][idx]
            t = it.get("type")
            if t == "consume":
                parts = []
                if "hp" in it:
                    hv = it["hp"] + s["affection"].get("lina", 0) // 10
                    s["hp"] = min(s["max_hp"], s["hp"] + hv)
                    parts.append(f"恢复 {hv} HP")
                if "mp" in it:
                    s["mp"] = min(s["max_mp"], s["mp"] + it["mp"])
                    parts.append(f"恢复 {it['mp']} MP")
                s["inventory"].pop(idx)
                self.log(f"🧪 使用 {it['name']}，{('，'.join(parts)) if parts else '无效果'}")
                win.destroy()
                self.refresh_status()
                self.action_inventory()
            elif t in ("weapon", "armor"):
                slot = "weapon" if t == "weapon" else "armor"
                if s["equip"].get(slot):
                    s["inventory"].append(s["equip"][slot])
                s["equip"][slot] = it
                s["inventory"].pop(idx)
                self.log(f"✅ 装备 {it['name']}")
                win.destroy()
                self.refresh_status()
                self.action_inventory()
            else:
                messagebox.showinfo("提示", f"该物品无法使用/装备：{it['name']}")

        def drop_item():
            sel = listbox.curselection()
            if not sel:
                return
            it = s["inventory"][sel[0]]
            if it.get("type") == "quest":
                messagebox.showinfo("提示", "任务道具不能丢弃")
                return
            s["inventory"].pop(sel[0])
            win.destroy()
            self.log(f"丢弃了 {it['name']}")
            self.action_inventory()

        tk.Button(btnf, text="使用/装备", command=use_item, bg="#4a90d9", fg="white",
                  font=("微软雅黑",11), relief="flat", padx=10).pack(side="left", padx=4)
        tk.Button(btnf, text="丢弃", command=drop_item, bg="#c0392b", fg="white",
                  font=("微软雅黑",11), relief="flat", padx=10).pack(side="left", padx=4)

    # ==================== 商店 ====================
    def action_shop(self):
        win, body = self._popup("道具商店", 640, 580, scroll=False)
        s = self.state

        wrap = tk.Frame(body, bg="#1e1e2e")
        wrap.pack(fill="both", expand=True, padx=10, pady=10)

        listbox = tk.Listbox(wrap, bg="#12121c", fg="#e0e0e0", font=("Consolas",11),
                             selectbackground="#4a90d9", relief="flat", activestyle="none")
        sb = tk.Scrollbar(wrap, command=listbox.yview)
        listbox.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        listbox.pack(side="left", fill="both", expand=True)
        bind_listbox_wheel(listbox)

        keys = list(ITEMS.keys())
        for k in keys:
            it = ITEMS[k]
            listbox.insert("end", f"{it['name']:<12} | {it['desc']:<18} | {it['price']} 金")

        def buy():
            sel = listbox.curselection()
            if not sel:
                return
            k = keys[sel[0]]
            it = ITEMS[k]
            if s["gold"] < it["price"]:
                messagebox.showwarning("金币不足", "你没有足够的金币")
                return
            s["gold"] -= it["price"]
            s["inventory"].append(make_item(k))
            self.log(f"🛒 购买 {it['name']}，花费 {it['price']} 金")
            self.refresh_status()

        tk.Button(body, text="购买", command=buy, bg="#27ae60", fg="white",
                  font=("微软雅黑",12,"bold"), relief="flat",
                  padx=30, pady=6).pack(pady=6)

    # ==================== 服装店 / 换装 ====================
    def action_cloth_shop(self):
        win, body = self._popup("服装商店", 560, 520)
        s = self.state
        for cid, c in CLOTHES.items():
            owned = cid in s["owned_clothes"]
            bonus = " ".join(f"{k}+{v}" for k, v in c["bonus"].items()) or "无属性"
            txt = f"{c['name']}   [{bonus}]   {c['price']}金" + ("   ✅已拥有" if owned else "")

            def buy(_cid=cid):
                c2 = CLOTHES[_cid]
                if _cid in s["owned_clothes"]:
                    messagebox.showinfo("已拥有", "你已拥有该服装")
                    return
                if s["gold"] < c2["price"]:
                    messagebox.showwarning("金币不足", "金币不足")
                    return
                s["gold"] -= c2["price"]
                s["owned_clothes"].append(_cid)
                self.log(f"👗 购买服装：{c2['name']}")
                self.refresh_status()

            tk.Button(body, text=txt, anchor="w", font=("微软雅黑",11),
                      bg="#3a3a52", fg="white", relief="flat",
                      activebackground="#5a5a7a", command=buy
                      ).pack(fill="x", padx=10, pady=3)

    def action_wear_cloth(self):
        win, body = self._popup("更换服装", 480, 500)
        s = self.state
        if not s["owned_clothes"]:
            tk.Label(body, text="还没有任何服装", font=("微软雅黑",12),
                     fg="#999", bg="#1e1e2e").pack(pady=20)
            return
        cur = s["wearing"].get("player")
        cur_name = CLOTHES[cur]["name"] if cur else "无"
        tk.Label(body, text=f"当前穿着：{cur_name}", font=("微软雅黑",12),
                 fg="#f5c542", bg="#1e1e2e").pack(pady=6)

        def wear(_cid=None):
            s["wearing"]["player"] = _cid
            name = CLOTHES[_cid]["name"] if _cid else "（无）"
            self.log(f"👕 你穿上了 {name}")
            win.destroy()
            self.refresh_status()

        tk.Button(body, text="脱下服装", command=lambda: wear(None),
                  bg="#c0392b", fg="white", font=("微软雅黑",11),
                  relief="flat").pack(pady=4, fill="x", padx=10)
        for cid in s["owned_clothes"]:
            c = CLOTHES[cid]
            tk.Button(body, text=c["name"], font=("微软雅黑",11), bg="#3a3a52",
                      fg="white", relief="flat", activebackground="#5a5a7a",
                      command=lambda _c=cid: wear(_c)).pack(fill="x", padx=10, pady=2)

    # ==================== 伙伴 ====================
    def action_companions(self):
        win, body = self._popup("伙伴队伍", 600, 560)
        s = self.state
        for cid, c in s["companions"].items():
            if cid in s["team"]:
                status = "✅队伍中"
            elif c["recruited"]:
                status = "已招募"
            else:
                status = "未招募"
            txt = f"{c['name']} · {c['race']}·{c['role']}   Lv.{c['level']}   好感{c['affection']}   {status}"
            tk.Button(body, text=txt, anchor="w", font=("微软雅黑",11),
                      bg="#3a3a52", fg="white", relief="flat",
                      activebackground="#5a5a7a",
                      command=lambda _c=cid, _w=win: self._companion_detail(_c, _w)
                      ).pack(fill="x", padx=10, pady=3)

    def _companion_detail(self, cid, parent_win):
        win, body = self._popup(f"伙伴 - {self.state['companions'][cid]['name']}", 460, 460)
        c = self.state["companions"][cid]

        def refresh():
            for w in body.winfo_children():
                w.destroy()
            tk.Label(body, text=f"{c['name']} · {c['race']}·{c['role']}",
                     font=("微软雅黑",14,"bold"), fg="#f5c542",
                     bg="#1e1e2e").pack(pady=6)
            mh, atk, df = self.calc_comp_stats(cid)
            info = (f"Lv.{c['level']}   HP:{c['current_hp']}/{mh}   MP:{c['current_mp']}/{c['base_mp']}\n"
                    f"ATK:{atk}   DEF:{df}   好感:{c['affection']}")
            tk.Label(body, text=info, font=("微软雅黑",11), fg="#cccccc",
                     bg="#1e1e2e", justify="left").pack(pady=6)

            if cid in self.state["team"]:
                tk.Button(body, text="对话（+8好感）", bg="#4a90d9", fg="white",
                          font=("微软雅黑",11), relief="flat", width=20,
                          command=lambda: self._comp_talk(cid, refresh)).pack(pady=3)
                tk.Button(body, text="离队", bg="#c0392b", fg="white",
                          font=("微软雅黑",11), relief="flat", width=20,
                          command=lambda: self._comp_leave(cid, refresh)).pack(pady=3)
            elif c["recruited"]:
                tk.Button(body, text="邀请入队", bg="#27ae60", fg="white",
                          font=("微软雅黑",11), relief="flat", width=20,
                          command=lambda: self._comp_join(cid, refresh)).pack(pady=3)
            else:
                tk.Button(body, text="接取招募任务", bg="#e67e22", fg="white",
                          font=("微软雅黑",11), relief="flat", width=20,
                          command=lambda: self._comp_quest(cid, refresh)).pack(pady=3)
                # 补充：可以直接用任务道具完成招募
                if c["recruit_quest"] == "cave_iron" and self.state.get("have_iron_ore"):
                    def finish():
                        c["recruited"] = True
                        self.log(f"🎉 {c['name']} 加入了你！")
                        refresh()
                    tk.Button(body, text="交付优质铁矿石（完成招募）", bg="#27ae60",
                              fg="white", font=("微软雅黑",11), relief="flat",
                              width=26, command=finish).pack(pady=3)

        refresh()

    def _comp_talk(self, cid, refresh):
        c = self.state["companions"][cid]
        c["affection"] += 8
        self.log(f"💬 与 {c['name']} 交谈，好感+8（当前 {c['affection']}）")
        refresh()

    def _comp_leave(self, cid, refresh):
        if cid in self.state["team"]:
            self.state["team"].remove(cid)
            self.log(f"{self.state['companions'][cid]['name']} 回到营地")
        refresh()

    def _comp_join(self, cid, refresh):
        if cid not in self.state["team"]:
            self.state["team"].append(cid)
            self.log(f"👥 {self.state['companions'][cid]['name']} 加入队伍！")
        refresh()

    def _comp_quest(self, cid, refresh):
        c = self.state["companions"][cid]
        qid = c["recruit_quest"]
        for q in self.state["quest_list"]:
            if q["id"] == qid:
                self.log("已接取该任务")
                refresh()
                return
        self.state["quest_list"].append(
            {"id": qid, "desc": f"招募{c['name']}", "progress": 0, "target": 1, "complete": False})
        self.log(f"📜 接取招募任务：{qid}")
        refresh()

    # ==================== 女主 ====================
    def action_heroines(self):
        win, body = self._popup("女主养成", 600, 560)
        s = self.state
        for hid, h in s["heroines"].items():
            aff = s["affection"].get(hid, 0)
            stage = self._aff_stage(hid, aff)
            team = "✅队伍中" if h.get("in_team") else "🏕️营地"
            txt = f"{h['name']} · {h['role']}   Lv.{h['level']}   好感{aff}   {stage}   {team}"
            tk.Button(body, text=txt, anchor="w", font=("微软雅黑",11),
                      bg="#3a3a52", fg="white", relief="flat",
                      activebackground="#5a5a7a",
                      command=lambda _h=hid, _w=win: self._heroine_detail(_h, _w)
                      ).pack(fill="x", padx=10, pady=3)

    def _aff_stage(self, hid, aff):
        if self.state["heroine_confess"].get(hid):
            return "💍恋人"
        if aff >= 100:
            return "💘可告白"
        if aff >= 60:
            return "亲密"
        if aff >= 30:
            return "友好"
        if aff >= 10:
            return "相识"
        return "陌生"

    def _heroine_detail(self, hid, parent_win):
        win, body = self._popup(f"女主 - {self.state['heroines'][hid]['name']}", 500, 540)

        def refresh():
            for w in body.winfo_children():
                w.destroy()
            s = self.state
            h = s["heroines"][hid]
            aff = s["affection"].get(hid, 0)
            mh, atk, df = self.calc_heroine_stats(hid)
            tk.Label(body, text=f"{h['name']} · {h['role']}",
                     font=("微软雅黑",14,"bold"), fg="#f5c542",
                     bg="#1e1e2e").pack(pady=6)
            info = (f"Lv.{h['level']}   HP:{h['current_hp']}/{mh}   MP:{h['current_mp']}/{h['base_mp']}\n"
                    f"ATK:{atk}   DEF:{df}   好感:{aff}  {self._aff_stage(hid, aff)}\n"
                    f"羁绊：{h['buff_desc']}")
            tk.Label(body, text=info, font=("微软雅黑",11), fg="#cccccc",
                     bg="#1e1e2e", justify="left").pack(pady=6)

            tk.Button(body, text="💬 对话 (+3好感)", bg="#4a90d9", fg="white",
                      font=("微软雅黑",11), relief="flat", width=22,
                      command=lambda: self._heroine_talk(hid, refresh)).pack(pady=2)
            tk.Button(body, text="🎁 送礼", bg="#e67e22", fg="white",
                      font=("微软雅黑",11), relief="flat", width=22,
                      command=lambda: self._heroine_gift(hid, refresh)).pack(pady=2)
            tk.Button(body, text="🌙 约会 (100金)", bg="#9b59b6", fg="white",
                      font=("微软雅黑",11), relief="flat", width=22,
                      command=lambda: self._heroine_date(hid, refresh)).pack(pady=2)
            tk.Button(body, text="💍 告白", bg="#e91e63", fg="white",
                      font=("微软雅黑",11), relief="flat", width=22,
                      command=lambda: self._heroine_confess(hid, refresh)).pack(pady=2)
            if h.get("in_team"):
                tk.Button(body, text="🏕️ 离队", bg="#7f8c8d", fg="white",
                          font=("微软雅黑",11), relief="flat", width=22,
                          command=lambda: self._heroine_leave(hid, refresh)).pack(pady=2)
            else:
                tk.Button(body, text="✨ 邀请入队", bg="#27ae60", fg="white",
                          font=("微软雅黑",11), relief="flat", width=22,
                          command=lambda: self._heroine_join(hid, refresh)).pack(pady=2)

        refresh()

    def _heroine_talk(self, hid, refresh):
        s = self.state
        h = s["heroines"][hid]
        aff = s["affection"].get(hid, 0)
        if aff < 30:
            pool = h["lines"]["low"]
        elif aff < 60:
            pool = h["lines"]["mid"]
        else:
            pool = h["lines"]["high"]
        line = random.choice(pool)
        s["affection"][hid] = aff + 3
        self.log(f"💬 {h['name']}：{line}  (好感+3)")
        refresh()

    def _heroine_gift(self, hid, refresh):
        s = self.state
        h = s["heroines"][hid]
        gifts = [(i, it) for i, it in enumerate(s["inventory"]) if it.get("type") == "gift"]
        if not gifts:
            messagebox.showinfo("无礼物", "背包里没有礼物，去商店购买吧")
            return

        gwin, gbody = self._popup("选择礼物", 460, 460)
        fav_key = h.get("fav")

        def give(idx, it, w):
            val = it.get("aff", 0)
            extra = ""
            # 【BUG 修复】用物品 key 与女主喜好比对，心仪礼物 1.5 倍加成
            if fav_key and item_key_of(it) == fav_key:
                val = int(val * 1.5)
                extra = "（心仪礼物！）"
            s["affection"][hid] = s["affection"].get(hid, 0) + val
            s["inventory"].pop(idx)
            self.log(f"🎁 送 {h['name']} {it['name']}，好感+{val}{extra}")
            w.destroy()
            refresh()

        for i, it in gifts:
            tk.Button(gbody, text=f"{it['name']}  (好感+{it.get('aff',0)})",
                      font=("微软雅黑",11), bg="#3a3a52", fg="white",
                      relief="flat", activebackground="#5a5a7a",
                      command=lambda _i=i, _it=it, _w=gwin: give(_i, _it, _w)
                      ).pack(fill="x", padx=10, pady=3)

    def _heroine_date(self, hid, refresh):
        s = self.state
        cost = 100
        if s["gold"] < cost:
            messagebox.showwarning("金币不足", f"约会需要 {cost} 金币")
            return
        s["gold"] -= cost
        val = random.randint(12, 25)
        s["affection"][hid] = s["affection"].get(hid, 0) + val
        self.log(f"🌙 与 {s['heroines'][hid]['name']} 约会，好感+{val}")
        self.refresh_status()
        refresh()

    def _heroine_confess(self, hid, refresh):
        s = self.state
        if s["heroine_confess"].get(hid):
            messagebox.showinfo("提示", "你们已经是恋人了")
            return
        if s["affection"].get(hid, 0) < 100:
            messagebox.showinfo("提示", "好感度不足100，无法告白")
            return
        s["heroine_confess"][hid] = True
        self.log(f"💕 {s['heroines'][hid]['name']} 接受了你的告白！")
        refresh()

    def _heroine_join(self, hid, refresh):
        s = self.state
        if s["affection"].get(hid, 0) < 30:
            messagebox.showinfo("提示", "好感度不足30，无法入队")
            return
        s["heroines"][hid]["in_team"] = True
        self.log(f"✨ {s['heroines'][hid]['name']} 加入队伍！")
        refresh()

    def _heroine_leave(self, hid, refresh):
        s = self.state
        s["heroines"][hid]["in_team"] = False
        self.log(f"{s['heroines'][hid]['name']} 回到营地")
        refresh()

    # ==================== NPC ====================
    def action_npc(self):
        loc = self.state["location"]
        npcs = NPCS.get(loc, [])
        if not npcs:
            messagebox.showinfo("提示", "这个场景没有可互动的NPC")
            return
        win, body = self._popup(f"{SCENES[loc]['name']} - NPC列表", 460, 440)
        for n in npcs:
            tk.Button(body, text=n["name"], font=("微软雅黑",12), bg="#3a3a52",
                      fg="white", relief="flat", activebackground="#5a5a7a",
                      command=lambda _n=n, _w=win: self._talk_npc(_n, _w)
                      ).pack(fill="x", padx=10, pady=4)

    def _talk_npc(self, npc, parent_win):
        try:
            parent_win.destroy()
        except tk.TclError:
            pass

        win, body = self._popup(f"NPC - {npc['name']}", 520, 440)
        for line in npc.get("dialog", []):
            tk.Label(body, text=f"> {line}", font=("微软雅黑",11), fg="#cccccc",
                     bg="#1e1e2e", wraplength=440, justify="left",
                     anchor="w").pack(fill="x", padx=10, pady=4)

        action = npc.get("action")
        s = self.state

        def do_action():
            if action == "heal":
                _, _, mh = self.calc_total_stats()
                s["hp"] = mh
                s["mp"] = s["max_mp"]
                for cid, c in s["companions"].items():
                    chp, _, _ = self.calc_comp_stats(cid)
                    c["current_hp"] = chp
                    c["current_mp"] = c["base_mp"]
                for hid, h in s["heroines"].items():
                    hhp, _, _ = self.calc_heroine_stats(hid)
                    h["current_hp"] = hhp
                    h["current_mp"] = h["base_mp"]
                self.log("🌿 全队 HP/MP 恢复！")
            elif action == "shop":
                self.action_shop()
            elif action == "unlock_ruin":
                if not s["ruin_unlock"]:
                    s["ruin_unlock"] = True
                    self.log("🗺️ 遗迹已解锁！")
            elif action == "unlock_snow":
                if not s["snow_unlock"]:
                    s["snow_unlock"] = True
                    self.log("🗺️ 雪原已解锁！")
            elif action == "unlock_harbor":
                if not s["harbor_unlock"]:
                    s["harbor_unlock"] = True
                    self.log("🗺️ 港湾已解锁！")
            elif action == "unlock_graveyard":
                if not s["graveyard_unlock"]:
                    s["graveyard_unlock"] = True
                    self.log("🗺️ 墓园已解锁！")
            elif action == "unlock_dragon":
                if not s["dragon_unlock"]:
                    s["dragon_unlock"] = True
                    self.log("🗺️ 龙域已解锁！")
            elif action == "quest_moonflower":
                if not s["quest_moonflower"] and not s["moonflower_done"]:
                    s["quest_moonflower"] = True
                    self.log("📜 接取任务：月光花净化泉水")
            elif action == "bless":
                s["base_attack"] += 3
                _, _, mh = self.calc_total_stats()
                s["hp"] = mh
                s["mp"] = s["max_mp"]
                self.log("🐉 龙之祝福：攻击永久+3，HP/MP回满")
            elif action == "unlock_cave":
                if not s["cave_unlock"]:
                    s["cave_unlock"] = True
                    self.log("🗺️ 洞穴已解锁！")

            if npc.get("gift"):
                gk = npc["gift"]
                if gk in ITEMS:
                    s["inventory"].append(make_item(gk))
                    self.log(f"🎁 获得 {ITEMS[gk]['name']}")

            self.refresh_status()
            try:
                win.destroy()
            except tk.TclError:
                pass

        if action or npc.get("gift"):
            tk.Button(body, text="接受 / 继续", font=("微软雅黑",11,"bold"),
                      bg="#27ae60", fg="white", relief="flat", padx=20, pady=6,
                      command=do_action).pack(pady=12)

    # ==================== 任务日志 ====================
    def action_quests(self):
        win, body = self._popup("任务日志", 560, 540)
        s = self.state
        txt = []
        txt.append("📜 主线任务：击败魔王，终结黑暗！")
        txt.append("   状态：" + ("✅已完成" if s["game_over"] else "🔄进行中"))
        txt.append("")
        txt.append("【月光花支线】")
        if s["moonflower_done"]:
            txt.append("   ✅已完成")
        elif s["quest_moonflower"]:
            txt.append(f"   收集月光花 {s['moonflower_count']}/3")
        else:
            txt.append("   未接取（去找村长）")
        txt.append("")
        txt.append("【女主养成】")
        for hid, h in s["heroines"].items():
            aff = s["affection"].get(hid, 0)
            txt.append(f"   {h['name']}：好感{aff}  {self._aff_stage(hid, aff)}")
        txt.append("")
        txt.append("【伙伴招募任务】")
        any_q = False
        for cid, c in s["companions"].items():
            if not c["recruited"]:
                txt.append(f"   {c['name']}：{c['recruit_quest']}")
                any_q = True
        if not any_q:
            txt.append("   （全部已招募）")

        tk.Label(body, text="\n".join(txt), font=("Consolas",11), fg="#cccccc",
                 bg="#1e1e2e", justify="left", anchor="w",
                 wraplength=520).pack(fill="x", padx=14, pady=12)

    # ==================== 状态 ====================
    def action_status(self):
        win, body = self._popup("角色状态", 600, 560)
        s = self.state
        atk, df, mh = self.calc_total_stats()
        lines = []
        lines.append(f"🧙 {s['name']}   Lv.{s['level']}   (经验 {s['exp']}/{s['next_exp']})")
        lines.append(f"HP: {s['hp']}/{mh}    MP: {s['mp']}/{s['max_mp']}")
        lines.append(f"攻击 {atk}   防御 {df}   金币 {s['gold']}")
        w = s["equip"]["weapon"]["name"] if s["equip"].get("weapon") else "无"
        a = s["equip"]["armor"]["name"] if s["equip"].get("armor") else "无"
        lines.append(f"武器: {w}   防具: {a}")
        cl = s["wearing"].get("player")
        lines.append(f"服装: {CLOTHES[cl]['name'] if cl else '无'}")
        lines.append("")
        lines.append("💕【女主羁绊】")
        for hid, h in s["heroines"].items():
            aff = s["affection"].get(hid, 0)
            lines.append(f"   {h['name']} Lv.{h['level']}  好感{aff}  [{self._aff_stage(hid, aff)}]")
        lines.append("")
        lines.append("👥【伙伴队伍】")
        if not s["team"]:
            lines.append("   （空）")
        for cid in s["team"]:
            c = s["companions"][cid]
            lines.append(f"   {c['name']} Lv.{c['level']}  好感{c['affection']}")
        lines.append("")
        lines.append("📦【背包】")
        if not s["inventory"]:
            lines.append("   （空）")
        for it in s["inventory"]:
            lines.append(f"   · {it['name']}")

        tk.Label(body, text="\n".join(lines), font=("Consolas",11), fg="#e0e0e0",
                 bg="#1e1e2e", justify="left", anchor="w",
                 wraplength=560).pack(fill="x", padx=14, pady=12)

    # ==================== 装备 ====================
    def action_equip(self):
        win, body = self._popup("选择要装备的角色", 460, 460)
        s = self.state
        tk.Button(body, text="🧙 主角", font=("微软雅黑",12), bg="#4a90d9",
                  fg="white", relief="flat",
                  command=lambda: (win.destroy(), self.action_inventory())
                  ).pack(fill="x", padx=10, pady=4)
        if not s["team"]:
            tk.Label(body, text="（队伍中没有伙伴）", font=("微软雅黑",11),
                     fg="#999", bg="#1e1e2e").pack(pady=10)
        for cid in s["team"]:
            c = s["companions"][cid]
            tk.Button(body, text=f"👤 {c['name']}", font=("微软雅黑",12),
                      bg="#3a3a52", fg="white", relief="flat",
                      activebackground="#5a5a7a",
                      command=lambda _c=cid, _w=win: self._equip_for(_c, _w)
                      ).pack(fill="x", padx=10, pady=4)

    def _equip_for(self, cid, parent_win):
        try:
            parent_win.destroy()
        except tk.TclError:
            pass
        win, body = self._popup(f"为 {self.state['companions'][cid]['name']} 装备", 520, 520, scroll=False)
        s = self.state
        c = s["companions"][cid]

        wrap = tk.Frame(body, bg="#1e1e2e")
        wrap.pack(fill="both", expand=True, padx=10, pady=10)
        listbox = tk.Listbox(wrap, bg="#12121c", fg="#e0e0e0", font=("Consolas",11),
                             relief="flat", activestyle="none",
                             selectbackground="#4a90d9")
        sb = tk.Scrollbar(wrap, command=listbox.yview)
        listbox.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        listbox.pack(side="left", fill="both", expand=True)
        bind_listbox_wheel(listbox)

        cand = [(i, it) for i, it in enumerate(s["inventory"])
                if it.get("type") in ("weapon", "armor")]
        if not cand:
            listbox.insert("end", "（背包里没有可装备的物品）")
        for i, it in cand:
            listbox.insert("end", f"[{it['type']}] {it['name']} - {it.get('desc','')}")

        def equip():
            sel = listbox.curselection()
            if not sel or not cand:
                return
            i, it = cand[sel[0]]
            slot = "weapon" if it["type"] == "weapon" else "armor"
            if c["equip"].get(slot):
                s["inventory"].append(c["equip"][slot])
            c["equip"][slot] = it
            s["inventory"].pop(i)
            self.log(f"✅ {c['name']} 装备了 {it['name']}")
            win.destroy()

        tk.Button(body, text="装备", command=equip, bg="#27ae60", fg="white",
                  font=("微软雅黑",12,"bold"), relief="flat",
                  padx=20, pady=6).pack(pady=8)

    # ==================== 锻造 ====================
    def action_forge(self):
        if "toren" not in self.state["team"]:
            messagebox.showinfo("提示", "需要托伦在队伍中才能锻造")
            return
        win, body = self._popup("托伦锻造工坊", 460, 460)
        s = self.state

        def count_mat(name):
            return sum(1 for x in s["inventory"] if x.get("name") == name)

        recipes = [
            ("铁剑", "iron_sword", {"铁矿石": 2}),
            ("皮甲", "leather_armor", {"铁矿石": 1}),
            ("钢剑", "steel_sword", {"钢锭": 2}),
            ("锁子甲", "chain_armor", {"钢锭": 2}),
        ]

        def refresh():
            for w in body.winfo_children():
                w.destroy()
            tk.Label(body, text=f"铁矿石 ×{count_mat('铁矿石')}    钢锭 ×{count_mat('钢锭')}",
                     font=("微软雅黑",11), fg="#9ad4ff", bg="#1e1e2e").pack(pady=8)

            for name, key, need in recipes:
                need_txt = "  ".join(f"{k}×{v}" for k, v in need.items())
                tk.Button(body, text=f"锻造 {name}   （需要 {need_txt}）",
                          font=("微软雅黑",11), bg="#3a3a52", fg="white",
                          relief="flat", activebackground="#5a5a7a",
                          command=lambda _k=key, _n=need: craft(_k, _n)
                          ).pack(fill="x", padx=10, pady=4)

        def craft(key, need):
            for mat, cnt in need.items():
                if count_mat(mat) < cnt:
                    messagebox.showwarning("材料不足", f"缺少 {mat}（需要 {cnt} 个）")
                    return
            for mat, cnt in need.items():
                removed = 0
                for i in range(len(s["inventory"]) - 1, -1, -1):
                    if s["inventory"][i].get("name") == mat and removed < cnt:
                        s["inventory"].pop(i)
                        removed += 1
            s["inventory"].append(make_item(key))
            self.log(f"🔨 锻造成功：{ITEMS[key]['name']}")
            refresh()

        refresh()

    # ==================== 修改器 ====================
    def action_cheat(self):
        win, body = self._popup("内置修改器", 460, 540)
        s = self.state

        def do(kind):
            if kind == "allitem":
                for k in ITEMS:
                    s["inventory"].append(make_item(k))
                self.log("✅ 全部道具已加入背包")
            elif kind == "allcloth":
                for cid in CLOTHES:
                    if cid not in s["owned_clothes"]:
                        s["owned_clothes"].append(cid)
                self.log("✅ 全部服装入库")
            elif kind == "gold":
                s["gold"] += 99999
                self.log("💰 金币+99999")
            elif kind == "maxstat":
                s["max_hp"] = 999; s["hp"] = 999
                s["max_mp"] = 999; s["mp"] = 999
                s["base_attack"] = 99
                s["base_defense"] = 99
                self.log("✅ 主角属性拉满")
            elif kind == "unlockall":
                for k in SCENE_UNLOCK_KEY.values():
                    s[k] = True
                self.log("✅ 所有场景解锁")
            elif kind == "aff":
                for c in s["companions"].values():
                    c["affection"] += 50
                self.log("✅ 伙伴好感+50")
            elif kind == "heromax":
                for hid in s["affection"]:
                    s["affection"][hid] = 100
                self.log("✅ 女主好感拉满")
            elif kind == "herjoin":
                for hid, h in s["heroines"].items():
                    h["in_team"] = True
                    if s["affection"].get(hid, 0) < 30:
                        s["affection"][hid] = 30
                self.log("✅ 女主全部入队")
            elif kind == "compjoin":
                for cid, c in s["companions"].items():
                    c["recruited"] = True
                    if cid not in s["team"]:
                        s["team"].append(cid)
                self.log("✅ 伙伴全部入队")
            self.refresh_status()
            try:
                win.destroy()
            except tk.TclError:
                pass

        opts = [
            ("获得全部道具", "allitem"),
            ("获得全部服装", "allcloth"),
            ("金币 +99999", "gold"),
            ("主角属性拉满", "maxstat"),
            ("解锁全部场景", "unlockall"),
            ("伙伴好感 +50", "aff"),
            ("女主好感拉满", "heroine_max"),
            ("女主全部入队", "herjoin"),
            ("伙伴全部入队", "compjoin"),
        ]
        for text, k in opts:
            real_k = "heromax" if k == "heroine_max" else k
            tk.Button(body, text=text, font=("微软雅黑",11), bg="#3a3a52",
                      fg="white", relief="flat", activebackground="#5a5a7a",
                      command=lambda _k=real_k: do(_k)).pack(fill="x", padx=10, pady=3)

    # ==================== 战斗 ====================
    def start_battle(self, mid):
        m = dict(MONSTERS[mid])
        m["id"] = mid
        self._build_battle_ui(m)

    def _build_battle_ui(self, m):
        self._clear()
        self.in_battle = True

        top = tk.Frame(self.root, bg="#2a2a3e", height=60)
        top.pack(fill="x")
        top.pack_propagate(False)
        self.lbl_name = tk.Label(top, text="", font=("微软雅黑",13,"bold"),
                                 fg="#f5c542", bg="#2a2a3e")
        self.lbl_name.pack(side="left", padx=12)
        self.lbl_loc = tk.Label(top, text="", font=("微软雅黑",12),
                                fg="#9ad4ff", bg="#2a2a3e")
        self.lbl_loc.pack(side="left", padx=12)
        r = tk.Frame(top, bg="#2a2a3e")
        r.pack(side="right", padx=12)
        self.hp_bar = self._make_bar(r, "HP", "#e74c3c")
        self.mp_bar = self._make_bar(r, "MP", "#3498db")

        mid_frame = tk.Frame(self.root, bg="#1e1e2e")
        mid_frame.pack(fill="both", expand=True, padx=10, pady=8)

        mon_frame = tk.Frame(mid_frame, bg="#1e1e2e")
        mon_frame.pack(fill="x", pady=6)
        tk.Label(mon_frame, text=f"👹 {m['name']}", font=("微软雅黑",18,"bold"),
                 fg="#e74c3c", bg="#1e1e2e").pack(side="left")
        self.mon_hp_cv = tk.Canvas(mon_frame, width=300, height=22,
                                   bg="#1a1a28", highlightthickness=0)
        self.mon_hp_cv.pack(side="left", padx=12)
        self.mon_bar = self.mon_hp_cv.create_rectangle(0, 0, 300, 22,
                                                       fill="#e74c3c", outline="")
        self.mon_txt = self.mon_hp_cv.create_text(150, 11, text="", fill="white",
                                                  font=("微软雅黑",10,"bold"))

        self.team_frame = tk.Frame(mid_frame, bg="#12121c", padx=8, pady=8)
        self.team_frame.pack(fill="x", pady=4)

        log_frame = tk.Frame(mid_frame, bg="#1e1e2e")
        log_frame.pack(fill="both", expand=True, pady=4)
        self.log_text = tk.Text(log_frame, bg="#12121c", fg="#e0e0e0",
                                font=("Consolas",11), wrap="word",
                                relief="flat", padx=8, pady=6)
        sb = tk.Scrollbar(log_frame, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=sb.set, state="disabled")
        sb.pack(side="right", fill="y")
        self.log_text.pack(side="left", fill="both", expand=True)
        bind_wheel(self.log_text, self.log_text)

        bottom = tk.Frame(self.root, bg="#2a2a3e")
        bottom.pack(fill="x", pady=4)
        for text, cmd in [("⚔ 攻击", self._battle_attack),
                          ("🔥 技能", self._battle_skill),
                          ("🛡 防御", self._battle_defend),
                          ("🧪 道具", self._battle_item),
                          ("🏃 逃跑", self._battle_flee)]:
            tk.Button(bottom, text=text, font=("微软雅黑",12,"bold"),
                      bg="#3a3a52", fg="white", relief="flat",
                      activebackground="#5a5a7a", padx=20, pady=6,
                      command=cmd).pack(side="left", padx=6, pady=6)

        self.battle = {
            "monster": m,
            "monster_hp": m["hp"],
            "defending": False,
            "turn_done": False,
        }
        self.refresh_status()
        self._update_mon_hp()
        self._update_team_panel()
        self.log(f"⚔️ 战斗开始！敌人：{m['name']}")

    def _update_mon_hp(self):
        b = self.battle
        if not b:
            return
        m = b["monster"]
        ratio = max(0.0, b["monster_hp"] / max(m["hp"], 1))
        try:
            self.mon_hp_cv.coords(self.mon_bar, 0, 0, int(300 * ratio), 22)
            self.mon_hp_cv.itemconfigure(
                self.mon_txt, text=f"{max(0, b['monster_hp'])}/{m['hp']}")
        except tk.TclError:
            pass

    def _update_team_panel(self):
        try:
            for w in self.team_frame.winfo_children():
                w.destroy()
        except tk.TclError:
            return
        s = self.state
        atk, df, mh = self.calc_total_stats()
        tk.Label(self.team_frame,
                 text=f"🧙 {s['name']} Lv.{s['level']}  HP:{s['hp']}/{mh}  "
                      f"MP:{s['mp']}/{s['max_mp']}  ATK:{atk} DEF:{df}",
                 font=("微软雅黑",10), fg="#e0e0e0", bg="#12121c",
                 anchor="w").pack(fill="x")
        for cid in s["team"]:
            c = s["companions"][cid]
            chp, catk, cdef = self.calc_comp_stats(cid)
            st = "【倒地】" if c["current_hp"] <= 0 else ""
            tk.Label(self.team_frame,
                     text=f"👤 {c['name']} Lv.{c['level']} {st} "
                          f"HP:{c['current_hp']}/{chp} MP:{c['current_mp']}/{c['base_mp']}",
                     font=("微软雅黑",10), fg="#e0e0e0", bg="#12121c",
                     anchor="w").pack(fill="x")
        for hid, h in s["heroines"].items():
            if h.get("in_team"):
                hh, _, _ = self.calc_heroine_stats(hid)
                st = "【倒地】" if h["current_hp"] <= 0 else ""
                tk.Label(self.team_frame,
                         text=f"💗 {h['name']} Lv.{h['level']} {st} "
                              f"HP:{h['current_hp']}/{hh} MP:{h['current_mp']}/{h['base_mp']}",
                         font=("微软雅黑",10), fg="#ff9ec7", bg="#12121c",
                         anchor="w").pack(fill="x")

    def _battle_player_attack(self):
        atk, _, _ = self.calc_total_stats()
        dmg = max(1, atk - random.randint(0, 3))
        self.battle["monster_hp"] -= dmg
        self.log(f"⚔ 你攻击，造成 {dmg} 伤害")
        self._update_mon_hp()

    def _battle_attack(self):
        if not self.battle or self.battle.get("turn_done"):
            return
        self._battle_player_attack()
        self._battle_after_player()

    def _battle_skill(self):
        if not self.battle or self.battle.get("turn_done"):
            return
        s = self.state
        win, body = self._popup("选择技能", 480, 480)

        def close_and_next():
            try:
                win.destroy()
            except tk.TclError:
                pass
            self._battle_after_player()

        def use_main(sid, cost, dmg, heal):
            if self.battle.get("turn_done"):
                return
            if s["mp"] < cost:
                messagebox.showwarning("魔力不足", "MP不够")
                return
            s["mp"] -= cost
            if dmg:
                self.battle["monster_hp"] -= dmg
                self.log(f"🔥 你释放技能，造成 {dmg} 伤害")
                self._update_mon_hp()
            if heal:
                hv = heal + s["affection"].get("ella", 0) // 10
                _, _, mh = self.calc_total_stats()
                s["hp"] = min(mh, s["hp"] + hv)
                self.log(f"✨ 你恢复了 {hv} 生命")
            self.refresh_status()
            self._update_team_panel()
            close_and_next()

        tk.Label(body, text="【主角技能】", font=("微软雅黑",11,"bold"),
                 fg="#f5c542", bg="#1e1e2e").pack(pady=(8, 2), anchor="w", padx=12)
        for name, sid, cost, dmg, heal in [
            ("强力一击", "power_strike", 15, 25, 0),
            ("治愈术", "heal", 20, 0, 30),
        ]:
            tk.Button(body, text=f"{name}   MP-{cost}", font=("微软雅黑",11),
                      bg="#3a3a52", fg="white", relief="flat",
                      activebackground="#5a5a7a",
                      command=lambda _c=cost, _d=dmg, _h=heal: use_main(None, _c, _d, _h)
                      ).pack(fill="x", padx=10, pady=3)

        # 伙伴技能
        has_comp = False
        for cid in s["team"]:
            c = s["companions"][cid]
            if c["current_hp"] <= 0:
                continue
            sk = COMPANION_SKILLS.get(c["skill"])
            if not sk:
                continue
            if not has_comp:
                tk.Label(body, text="【伙伴技能】", font=("微软雅黑",11,"bold"),
                         fg="#8fe6a0", bg="#1e1e2e").pack(pady=(10, 2), anchor="w", padx=12)
                has_comp = True

            def use_comp(_cid=cid):
                if self.battle.get("turn_done"):
                    return
                cc = s["companions"][_cid]
                sk2 = COMPANION_SKILLS[cc["skill"]]
                if cc["current_mp"] < sk2["mp"]:
                    messagebox.showwarning("魔力不足", "伙伴MP不够")
                    return
                cc["current_mp"] -= sk2["mp"]
                if "damage" in sk2:
                    self.battle["monster_hp"] -= sk2["damage"]
                    self.log(f"🔥 {cc['name']} 释放 {sk2['name']}，造成 {sk2['damage']} 伤害")
                if "heal" in sk2:
                    cc["current_hp"] = min(cc["base_hp"], cc["current_hp"] + sk2["heal"])
                    self.log(f"✨ {cc['name']} 使用 {sk2['name']}，恢复了生命")
                self._update_mon_hp()
                self._update_team_panel()
                close_and_next()

            tk.Button(body, text=f"{c['name']} - {sk['name']} (MP-{sk['mp']})",
                      font=("微软雅黑",11), bg="#27ae60", fg="white",
                      relief="flat", activebackground="#1e8449",
                      command=use_comp).pack(fill="x", padx=10, pady=3)

        # 女主技能
        has_h = False
        for hid, h in s["heroines"].items():
            if not h.get("in_team") or h["current_hp"] <= 0:
                continue
            sk = HEROINE_SKILLS.get(h["skill"])
            if not sk:
                continue
            if not has_h:
                tk.Label(body, text="【女主技能】", font=("微软雅黑",11,"bold"),
                         fg="#ff9ec7", bg="#1e1e2e").pack(pady=(10, 2), anchor="w", padx=12)
                has_h = True

            def use_h(_hid=hid):
                if self.battle.get("turn_done"):
                    return
                hh = s["heroines"][_hid]
                sk2 = HEROINE_SKILLS[hh["skill"]]
                if hh["current_mp"] < sk2["mp"]:
                    messagebox.showwarning("魔力不足", "女主MP不够")
                    return
                hh["current_mp"] -= sk2["mp"]
                if "damage" in sk2:
                    dmg = sk2["damage"] + hh["level"] * 2
                    self.battle["monster_hp"] -= dmg
                    self.log(f"💗 {hh['name']} 释放 {sk2['name']}，造成 {dmg} 伤害")
                if "heal" in sk2:
                    hmax, _, _ = self.calc_heroine_stats(_hid)
                    hh["current_hp"] = min(hmax, hh["current_hp"] + sk2["heal"])
                    self.log(f"💗 {hh['name']} 释放 {sk2['name']}，恢复了生命")
                self._update_mon_hp()
                self._update_team_panel()
                close_and_next()

            tk.Button(body, text=f"{h['name']} - {sk['name']} (MP-{sk['mp']})",
                      font=("微软雅黑",11), bg="#9b59b6", fg="white",
                      relief="flat", activebackground="#7d3c98",
                      command=use_h).pack(fill="x", padx=10, pady=3)

    def _battle_defend(self):
        if not self.battle or self.battle.get("turn_done"):
            return
        self.battle["defending"] = True
        s = self.state
        regen = max(3, s["max_mp"] // 10)
        s["mp"] = min(s["max_mp"], s["mp"] + regen)
        self.log(f"🛡 防御姿态，恢复 {regen} MP（本回合伤害减半）")
        self.refresh_status()
        self._battle_after_player()

    def _battle_item(self):
        if not self.battle or self.battle.get("turn_done"):
            return
        s = self.state
        usable = [(i, it) for i, it in enumerate(s["inventory"])
                  if it.get("type") == "consume"]
        if not usable:
            messagebox.showinfo("提示", "没有可用消耗品")
            return

        win, body = self._popup("使用道具", 460, 460)

        def use(idx, it):
            if self.battle.get("turn_done"):
                return
            parts = []
            if "hp" in it:
                hv = it["hp"] + s["affection"].get("lina", 0) // 10
                s["hp"] = min(s["max_hp"], s["hp"] + hv)
                parts.append(f"恢复 {hv} HP")
            if "mp" in it:
                s["mp"] = min(s["max_mp"], s["mp"] + it["mp"])
                parts.append(f"恢复 {it['mp']} MP")
            s["inventory"].pop(idx)
            self.log(f"🧪 使用 {it['name']}，{('，'.join(parts)) if parts else '无效果'}")
            self.refresh_status()
            self._update_team_panel()
            try:
                win.destroy()
            except tk.TclError:
                pass
            self._battle_after_player()

        for i, it in usable:
            tk.Button(body, text=f"{it['name']} - {it.get('desc','')}",
                      font=("微软雅黑",11), bg="#3a3a52", fg="white",
                      relief="flat", activebackground="#5a5a7a",
                      command=lambda _i=i, _it=it: use(_i, _it)
                      ).pack(fill="x", padx=10, pady=3)

    def _battle_flee(self):
        if not self.battle or self.battle.get("turn_done"):
            return
        if random.random() > 0.5:
            self.battle["turn_done"] = True
            self.log("🏃 逃跑成功！")
            self.root.after(500, self._battle_end_flee)
        else:
            self.log("逃跑失败！")
            self._battle_after_player()

    def _battle_after_player(self):
        """玩家行动结束：判断怪物是否死亡，否则进入怪物回合"""
        if not self.battle:
            return
        self.battle["turn_done"] = True
        if self.battle["monster_hp"] <= 0:
            self.root.after(250, self._battle_end_win)
            return
        self.root.after(350, self._monster_turn)

    def _monster_turn(self):
        if not self.battle:
            return
        s = self.state

        # 女主自动出手
        for hid, h in s["heroines"].items():
            if not h.get("in_team") or h["current_hp"] <= 0:
                continue
            sk = HEROINE_SKILLS.get(h["skill"])
            if not sk:
                continue
            if h["current_mp"] >= sk["mp"] and random.random() < 0.4:
                h["current_mp"] -= sk["mp"]
                if "damage" in sk:
                    dmg = sk["damage"] + h["level"] * 2
                    self.battle["monster_hp"] -= dmg
                    self.log(f"💗 {h['name']} 自动出手，{dmg} 伤害")
                elif "heal" in sk:
                    hmax, _, _ = self.calc_heroine_stats(hid)
                    h["current_hp"] = min(hmax, h["current_hp"] + sk["heal"])
                    self.log(f"💗 {h['name']} 自动治疗")
                self._update_mon_hp()

        if self.battle["monster_hp"] <= 0:
            self.root.after(250, self._battle_end_win)
            return

        # 怪物攻击
        m = self.battle["monster"]
        _, df, _ = self.calc_total_stats()

        targets = ["player"]
        for cid in s["team"]:
            if s["companions"][cid]["current_hp"] > 0:
                targets.append(cid)
        for hid, h in s["heroines"].items():
            if h.get("in_team") and h["current_hp"] > 0:
                targets.append("H:" + hid)

        tgt = random.choice(targets)

        if tgt == "player":
            raw = max(1, m["attack"] - df)
            dmg = max(1, raw // 2) if self.battle["defending"] else raw
            s["hp"] -= dmg
            self.log(f"👹 {m['name']} 攻击你，{dmg} 伤害")
            if s["hp"] <= 0:
                s["hp"] = 0
                self.log("💀 你被击败了……")
                self.refresh_status()
                self._update_team_panel()
                self.root.after(800, self._battle_end_lose)
                return
        elif tgt.startswith("H:"):
            hid = tgt[2:]
            h = s["heroines"][hid]
            _, _, hd = self.calc_heroine_stats(hid)
            dmg = max(1, m["attack"] - hd)
            h["current_hp"] = max(0, h["current_hp"] - dmg)
            self.log(f"👹 {m['name']} 攻击 {h['name']}，{dmg} 伤害")
        else:
            c = s["companions"][tgt]
            _, _, cd = self.calc_comp_stats(tgt)
            dmg = max(1, m["attack"] - cd)
            c["current_hp"] = max(0, c["current_hp"] - dmg)
            self.log(f"👹 {m['name']} 攻击 {c['name']}，{dmg} 伤害")

        self.refresh_status()
        self._update_team_panel()
        self.battle["defending"] = False
        self.battle["turn_done"] = False

    def _battle_end_flee(self):
        """【BUG 修复】逃跑成功不再发放战斗奖励"""
        self.in_battle = False
        self.battle = None
        self.log("🏃 你成功逃离了战斗……")
        self._build_main_ui()
        self.log("返回冒险。")

    def _battle_end_win(self):
        if not self.battle:
            return
        b = self.battle
        s = self.state
        m = b["monster"]

        s["gold"] += m["gold"]
        self.log(f"🎉 击败 {m['name']}！金币+{m['gold']}，经验+{m['exp']}")

        self.gain_exp(m["exp"])
        for cid in s["team"]:
            self.gain_comp_exp(cid, max(3, m["exp"] // 2))
        for hid, h in s["heroines"].items():
            if h.get("in_team"):
                self.gain_hero_exp(hid, max(3, m["exp"] // 2))

        drop = random.choice(m["drop"])
        if drop and drop in ITEMS:
            s["inventory"].append(make_item(drop))
            self.log(f"🎁 掉落：{ITEMS[drop]['name']}")

        self.battle = None

        if m["id"] == "demon":
            s["game_over"] = True
            self.in_battle = False
            self._clear()
            frame = tk.Frame(self.root, bg="#1e1e2e")
            frame.pack(expand=True)
            tk.Label(frame, text="🏆 恭喜击败魔王，拯救这片大陆！",
                     font=("微软雅黑",26,"bold"), fg="#f5c542",
                     bg="#1e1e2e").pack(pady=40)
            tk.Button(frame, text="退出", font=("微软雅黑",14), bg="#4a90d9",
                      fg="white", relief="flat", padx=20, pady=8,
                      command=self.root.quit).pack()
            return

        self.root.after(600, self._return_to_main)

    def _battle_end_lose(self):
        self.in_battle = False
        self.battle = None
        self._clear()
        frame = tk.Frame(self.root, bg="#1e1e2e")
        frame.pack(expand=True)
        tk.Label(frame, text="💀 你被击败了……", font=("微软雅黑",26,"bold"),
                 fg="#e74c3c", bg="#1e1e2e").pack(pady=40)
        tk.Button(frame, text="重新开始", font=("微软雅黑",14), bg="#4a90d9",
                  fg="white", relief="flat", padx=20, pady=8,
                  command=self._build_start_screen).pack()

    def _return_to_main(self):
        self.in_battle = False
        self._build_main_ui()
        self.log("返回冒险。")

    # ==================== 成长 ====================
    def gain_exp(self, amount):
        s = self.state
        s["exp"] += amount
        leveled = False
        while s["exp"] >= s["next_exp"]:
            s["exp"] -= s["next_exp"]
            s["level"] += 1
            s["max_hp"] += 15
            s["max_mp"] += 8
            s["base_attack"] += 3
            s["base_defense"] += 2
            s["hp"] = s["max_hp"]
            s["mp"] = s["max_mp"]
            s["next_exp"] = int(s["next_exp"] * 1.5)
            leveled = True
        if leveled:
            self.log(f"🎉 升级！当前 Lv.{s['level']}")

    def gain_comp_exp(self, cid, amount):
        c = self.state["companions"][cid]
        c["exp"] += amount
        need = 50 * c["level"]
        while c["exp"] >= need:
            c["exp"] -= need
            c["level"] += 1
            c["base_hp"] += 8
            c["base_atk"] += 2
            c["base_def"] += 1
            c["base_mp"] += 5
            c["current_hp"] = c["base_hp"]
            c["current_mp"] = c["base_mp"]
            need = 50 * c["level"]
            self.log(f"🌟 {c['name']} 升级到 Lv.{c['level']}")

    def gain_hero_exp(self, hid, amount):
        h = self.state["heroines"][hid]
        h["exp"] += amount
        need = 60 * h["level"]
        while h["exp"] >= need:
            h["exp"] -= need
            h["level"] += 1
            h["base_hp"] += 10
            h["base_atk"] += 3
            h["base_def"] += 1
            h["base_mp"] += 6
            h["current_hp"] = h["base_hp"]
            h["current_mp"] = h["base_mp"]
            need = 60 * h["level"]
            self.log(f"💗 {h['name']} 升级到 Lv.{h['level']}")



# ============================================================
# 六、扩展系统（兼容旧存档，尽量保留原玩法）
# ============================================================
EXTENSION_VERSION = 2

WORLD_NODES = [
    ("forest_entrance", "🌲 森林入口", 90, 95, None),
    ("village", "🏘 冒险者村庄", 250, 80, None),
    ("cave", "⛏ 幽暗洞穴", 420, 140, "cave_unlock"),
    ("ruin", "🏛 古老遗迹", 580, 80, "ruin_unlock"),
    ("snow", "❄ 雪原", 730, 145, "snow_unlock"),
    ("harbor", "⚓ 港湾", 840, 280, "harbor_unlock"),
    ("graveyard", "☠ 墓园", 650, 340, "graveyard_unlock"),
    ("dragon_unlock", "🐉 龙域", 410, 350, "dragon_unlock"),
]

QUEST_DEFS = {
    "moonflower": {"name":"净化泉水", "desc":"在森林入口探索并收集3朵月光花。", "goal":3, "kind":"moonflower", "gold":120, "exp":60},
    "slime_hunt": {"name":"村庄除害", "desc":"击败5只史莱姆。", "goal":5, "kind":"kill:slime", "gold":100, "exp":45},
    "wolf_hunt": {"name":"猎人的委托", "desc":"击败3只野狼。", "goal":3, "kind":"kill:wolf", "gold":130, "exp":65},
    "ore_gather": {"name":"矿工的请求", "desc":"收集3份铁矿石。", "goal":3, "kind":"item:iron_ore", "gold":150, "exp":70},
    "boss_trial": {"name":"挑战深渊", "desc":"击败死神使者。", "goal":1, "kind":"kill:death_herald", "gold":300, "exp":160},
    "dragon_slayer": {"name":"终焉之龙", "desc":"击败黑龙。", "goal":1, "kind":"kill:black_dragon", "gold":500, "exp":250},
}
SET_BONUSES = {
    "铁卫套装": {"items":{"iron_sword","iron_armor"}, "atk":5, "def":5, "desc":"攻击+5，防御+5"},
    "龙鳞套装": {"items":{"dragon_axe","dragon_scale_armor"}, "atk":12, "def":10, "desc":"攻击+12，防御+10"},
    "天界套装": {"items":{"celestial_blade","celestial_armor"}, "atk":18, "def":16, "desc":"攻击+18，防御+16"},
}
DUNGEONS = {
    "goblin_den":{"name":"哥布林巢穴","unlock_level":3,"boss":"stone_golem","reward_gold":180,"reward_item":"steel_ingot"},
    "haunted_ruins":{"name":"幽魂遗迹","unlock_level":6,"boss":"death_herald","reward_gold":320,"reward_item":"abyss_dagger"},
    "dragon_lair":{"name":"巨龙巢穴","unlock_level":10,"boss":"black_dragon","reward_gold":600,"reward_item":"dragon_scale_armor"},
    "demon_throne":{"name":"魔王王座","unlock_level":15,"boss":"demon","reward_gold":1200,"reward_item":"celestial_blade"},
}
ACHIEVEMENT_DEFS = {
    "first_blood":("初出茅庐","赢得第一场战斗"),
    "hunter_10":("猎手","累计击败10只怪物"),
    "collector_10":("拾荒者","收集10种不同物品"),
    "friend_3":("伙伴齐心","招募3名伙伴"),
    "affection_100":("心意相通","任意女主好感达到100"),
    "boss_3":("屠龙勇者","完成3次副本"),
    "rich":("小有积蓄","持有3000金币"),
    "world_tour":("大陆旅人","解锁全部区域"),
    "home_owner":("安居乐业","将家园升到3级"),
    "ending":("传奇落幕","达成任意结局"),
}

def _ensure_extension_state(s):
    """为新开档和旧存档补齐扩展字段，不覆盖已有进度。"""
    defaults = {
        "extension_version": EXTENSION_VERSION,
        "world_unlocked": ["forest_entrance", "village"],
        "kill_counts": {},
        "bestiary": {},
        "quest_progress": {},
        "quest_claimed": [],
        "equipment_upgrade": {},
        "equipment_affixes": {},
        "home_level": 1,
        "home_materials": 0,
        "home_meals": 0,
        "home_last_rest": 0,
        "companion_events": [],
        "relationship_events": [],
        "dungeons_cleared": [],
        "achievements": [],
        "title": "初来乍到",
        "titles_unlocked": ["初来乍到"],
        "ending": "",
        "battle_wins": 0,
        "critical_hits": 0,
        "status_effects": [],
    }
    for k, v in defaults.items():
        if k not in s:
            s[k] = v.copy() if isinstance(v, (dict, list)) else v
    for key in QUEST_DEFS:
        s["quest_progress"].setdefault(key, 0)
    for mid in MONSTERS:
        s["bestiary"].setdefault(mid, {"seen": 0, "kills": 0})
        s["kill_counts"].setdefault(mid, 0)
    return s

def _extension_init_wrap(original):
    def wrapped(self, *args, **kwargs):
        result = original(self, *args, **kwargs)
        if self.state:
            _ensure_extension_state(self.state)
        return result
    return wrapped

def _extension_start_wrap(original):
    def wrapped(self, *args, **kwargs):
        result = original(self, *args, **kwargs)
        if self.state:
            _ensure_extension_state(self.state)
        return result
    return wrapped

_old_start_game = RPGApp._start_game
def _start_game_extended(self):
    _old_start_game(self)
    _ensure_extension_state(self.state)
RPGApp._start_game = _start_game_extended

_old_load_start = RPGApp._load_and_start
def _load_start_extended(self):
    _old_load_start(self)
    if self.state:
        _ensure_extension_state(self.state)
RPGApp._load_and_start = _load_start_extended

_old_action_load = RPGApp.action_load
def _action_load_extended(self):
    _old_action_load(self)
    if self.state:
        _ensure_extension_state(self.state)
RPGApp.action_load = _action_load_extended

# 扩展入口按钮：不改动旧按钮行为
_old_build_main_ui = RPGApp._build_main_ui
def _build_main_ui_extended(self):
    _old_build_main_ui(self)
    if not self.state:
        return
    try:
        bottom = next(w for w in self.root.winfo_children()
                      if isinstance(w, tk.Frame) and w.winfo_children()
                      and any(isinstance(c, tk.Button) for c in w.winfo_children()))
        # 原主界面底部按钮容器是最后一个 Frame
        bottom = self.root.winfo_children()[-1]
        tk.Button(bottom, text="扩展玩法", width=8, font=("微软雅黑",10,"bold"),
                  bg="#8e44ad", fg="white", relief="flat",
                  command=self.action_extensions).grid(row=2, column=0, padx=3, pady=3, sticky="ew")
    except Exception:
        pass
RPGApp._build_main_ui = _build_main_ui_extended

def _ext_log(self, msg):
    try:
        self.log(msg)
    except Exception:
        pass

def _ext_save(self):
    try:
        _ensure_extension_state(self.state)
        with open("save.json", "w", encoding="utf-8") as f:
            json.dump(self.state, f, ensure_ascii=False, indent=2)
        self.log("💾 扩展进度已保存。")
    except Exception as e:
        messagebox.showerror("存档失败", str(e))

def _ext_claim_quest(self, qid):
    s = self.state
    _ensure_extension_state(s)
    q = QUEST_DEFS[qid]
    if qid in s["quest_claimed"]:
        messagebox.showinfo("任务", "该任务奖励已经领取。")
        return
    progress = s["quest_progress"].get(qid, 0)
    if progress < q["goal"]:
        messagebox.showinfo("任务", f"进度尚未完成：{min(progress,q['goal'])}/{q['goal']}")
        return
    s["quest_claimed"].append(qid)
    s["gold"] += q["gold"]
    self.gain_exp(q["exp"])
    self.log(f"📜 任务完成：{q['name']}，金币+{q['gold']}，经验+{q['exp']}")
    self.action_quests_extended()

def _ext_quests(self):
    _ensure_extension_state(self.state)
    win, body = self._popup("完整任务日志", 650, 580)
    tk.Label(body, text="任务可以反复查看；完成后点击领取奖励。击败怪物、收集物品会自动累计进度。",
             wraplength=600, justify="left", fg="#9ad4ff", bg="#1e1e2e",
             font=("微软雅黑",10)).pack(fill="x", padx=10, pady=8)
    for qid, q in QUEST_DEFS.items():
        progress = self.state["quest_progress"].get(qid, 0)
        done = qid in self.state["quest_claimed"]
        line = f"{q['name']}  [{min(progress,q['goal'])}/{q['goal']}]  {'已领奖' if done else ('可领取' if progress >= q['goal'] else '进行中')}\n{q['desc']}"
        row = tk.Frame(body, bg="#2a2a3e", padx=8, pady=6)
        row.pack(fill="x", padx=8, pady=4)
        tk.Label(row, text=line, justify="left", anchor="w", wraplength=450,
                 fg="#eeeeee", bg="#2a2a3e", font=("微软雅黑",10)).pack(side="left", fill="x", expand=True)
        tk.Button(row, text="领取", command=lambda _q=qid: _ext_claim_quest(self, _q),
                  bg="#3a7d44", fg="white").pack(side="right", padx=5)
RPGApp.action_quests_extended = _ext_quests

def _ext_map(self):
    s = self.state
    _ensure_extension_state(s)
    win, body = self._popup("可视化世界地图", 900, 540)
    cv = tk.Canvas(body, width=860, height=410, bg="#172c35", highlightthickness=0)
    cv.pack(fill="both", expand=True, padx=8, pady=8)
    cv.create_text(430, 22, text="艾瑟兰大陆 · 探索地图", fill="#f5c542",
                   font=("微软雅黑",16,"bold"))
    coords = {sid:(x,y) for sid, label, x, y, req in WORLD_NODES}
    links = [("forest_entrance","village"),("village","cave"),("village","ruin"),
             ("ruin","snow"),("snow","harbor"),("harbor","graveyard"),("graveyard","dragon_unlock")]
    for a,b in links:
        x1,y1=coords[a]; x2,y2=coords[b]
        cv.create_line(x1,y1,x2,y2, fill="#73969b", width=3)
    for sid, label, x,y,req in WORLD_NODES:
        unlocked = sid in s["world_unlocked"] or (req and s.get(req,False)) or sid == s["location"]
        fill = "#2ecc71" if unlocked else "#555b63"
        cv.create_oval(x-54,y-22,x+54,y+22,fill=fill,outline="#e8e8e8",width=2)
        cv.create_text(x,y,text=label,fill="white",font=("微软雅黑",9,"bold"))
        if sid == s["location"]:
            cv.create_text(x,y+35,text="你在这里",fill="#f5c542",font=("微软雅黑",9))
        if unlocked:
            cv.tag_bind("node_"+sid, "<Button-1>", lambda e, _sid=sid: None)
            # 使用独立透明按钮确保各平台点击可靠
            tk.Button(body, text=f"前往：{SCENES[sid]['name']}",
                      command=lambda _sid=sid, _w=win: (_w.destroy(), self.state.__setitem__("location", _sid), self.log(f"🚶 你来到了【{SCENES[_sid]['name']}】"), self.refresh_status()),
                      bg="#3a3a52", fg="white").pack(fill="x", padx=10, pady=2)
RPGApp.action_world_map = _ext_map

def _ext_upgrade(self):
    s = self.state
    _ensure_extension_state(s)
    win, body = self._popup("装备强化与套装", 620, 540)
    tk.Label(body, text="选择背包中的武器/防具强化。每级消耗金币与铁矿石；强化等级会写入存档。",
             fg="#9ad4ff", bg="#1e1e2e", wraplength=580, justify="left").pack(padx=10,pady=8)
    equip_items = [(i,it) for i,it in enumerate(s["inventory"]) if it.get("type") in ("weapon","armor")]
    if not equip_items:
        tk.Label(body,text="背包里还没有可强化的装备。",fg="white",bg="#1e1e2e").pack(pady=10)
    for idx,it in equip_items:
        key = item_key_of(it)
        level = s["equipment_upgrade"].get(key,0)
        tk.Button(body, text=f"{it['name']} +{level}（强化费用 {100+level*120} 金币）",
                  command=lambda _i=idx,_it=it,_k=key: _ext_upgrade_one(self,_i,_it,_k),
                  bg="#3a3a52",fg="white").pack(fill="x",padx=10,pady=3)
    tk.Label(body, text="套装：铁卫（铁剑+铁甲）、龙鳞（龙鳞战斧+龙鳞甲）、天界（天界圣剑+天界圣铠）。装备穿戴后自动生效。",
             fg="#f5c542",bg="#1e1e2e",wraplength=580,justify="left").pack(fill="x",padx=10,pady=12)

def _ext_upgrade_one(self, idx, item, key):
    s=self.state
    level=s["equipment_upgrade"].get(key,0)
    cost=100+level*120
    if s["gold"] < cost:
        messagebox.showwarning("金币不足",f"需要 {cost} 金币。"); return
    if level >= 10:
        messagebox.showinfo("强化", "该装备已达到+10上限。"); return
    ore = next((i for i,x in enumerate(s["inventory"]) if item_key_of(x)=="iron_ore" or x.get("name")=="优质铁矿石"),None)
    if ore is None:
        messagebox.showwarning("材料不足","强化需要1份铁矿石（洞穴探索可获得）。"); return
    s["gold"]-=cost
    s["inventory"].pop(ore)
    s["equipment_upgrade"][key]=level+1
    # 提升物品本身属性，兼容现有装备计算逻辑
    stat = "atk" if item.get("type")=="weapon" else "def"
    item[stat] = item.get(stat,0)+2
    item["upgrade_level"] = level+1
    self.log(f"🔧 {item['name']} 强化成功，达到 +{level+1}！")
    _ext_save(self)
    self.action_equipment_upgrade()

def _ext_companion_story(self):
    s=self.state
    _ensure_extension_state(s)
    win, body=self._popup("伙伴剧情与好感事件",600,500)
    tk.Label(body,text="与已招募伙伴交谈可触发专属事件；每名伙伴的剧情只奖励一次，后续交谈提升少量好感。",
             fg="#9ad4ff",bg="#1e1e2e",wraplength=560,justify="left").pack(padx=10,pady=8)
    for cid,c in s["companions"].items():
        if not c.get("recruited"):
            continue
        event_done=cid in s["companion_events"]
        tk.Button(body,text=f"{c['name']} · 好感 {c.get('affection',0)} · {'剧情已完成' if event_done else '触发专属剧情'}",
                  command=lambda _cid=cid: _ext_companion_event(self,_cid),
                  bg="#3a3a52",fg="white").pack(fill="x",padx=10,pady=4)
    for hid,h in s["heroines"].items():
        aff=s["affection"].get(hid,0)
        if aff >= 30 and f"heroine:{hid}" not in s["relationship_events"]:
            tk.Button(body,text=f"与{h['name']}进行特别约会（好感{aff}）",
                      command=lambda _hid=hid: _ext_heroine_event(self,_hid),
                      bg="#7d3c98",fg="white").pack(fill="x",padx=10,pady=3)

def _ext_companion_event(self,cid):
    s=self.state;c=s["companions"][cid]
    if cid not in s["companion_events"]:
        s["companion_events"].append(cid)
        c["affection"]=c.get("affection",0)+25
        s["gold"]+=80
        self.log(f"📖 伙伴剧情：{c['name']}向你讲述了自己的过去。伙伴好感+25，金币+80。")
    else:
        c["affection"]=c.get("affection",0)+3
        self.log(f"💬 你与{c['name']}聊了会儿天，好感+3。")
    _ext_save(self)
    self.action_companion_story()

def _ext_heroine_event(self,hid):
    s=self.state
    s["relationship_events"].append(f"heroine:{hid}")
    s["affection"][hid]=min(200,s["affection"].get(hid,0)+15)
    h=s["heroines"][hid]
    self.log(f"💞 特别事件：{h['name']}与你度过了温馨的一天，好感+15。")
    if s["affection"][hid]>=100:
        title=f"{h['name']}的知己"
        if title not in s["titles_unlocked"]: s["titles_unlocked"].append(title)
    _ext_save(self)
    self.action_companion_story()

def _ext_home(self):
    s=self.state;_ensure_extension_state(s)
    win,body=self._popup("家园与生活",560,480)
    tk.Label(body,text=f"家园等级：{s['home_level']}  |  木材/建材：{s['home_materials']}  |  熟食：{s['home_meals']}",
             fg="#f5c542",bg="#1e1e2e",font=("微软雅黑",12,"bold")).pack(pady=10)
    tk.Label(body,text="探索有概率收集建材。升级家园可提高休息恢复和解锁生活成就。",
             fg="#cccccc",bg="#1e1e2e",wraplength=520).pack(pady=5)
    tk.Button(body,text="采集建材（消耗一次行动）",command=lambda: _ext_gather_home(self),
              bg="#3a3a52",fg="white").pack(fill="x",padx=12,pady=5)
    tk.Button(body,text=f"升级家园（需要 {s['home_level']*3} 建材、{s['home_level']*150} 金币）",
              command=lambda: _ext_upgrade_home(self),bg="#3a7d44",fg="white").pack(fill="x",padx=12,pady=5)
    tk.Button(body,text="烹饪便携餐食（消耗1建材，恢复全队部分HP/MP）",
              command=lambda: _ext_cook(self),bg="#8e6e35",fg="white").pack(fill="x",padx=12,pady=5)
    tk.Button(body,text="在家园休息（恢复全队并获得少量好感）",
              command=lambda: _ext_home_rest(self),bg="#3a3a52",fg="white").pack(fill="x",padx=12,pady=5)

def _ext_gather_home(self):
    s=self.state
    gain=random.randint(1,3);s["home_materials"]+=gain
    self.log(f"🪵 你收集到 {gain} 份建材。")
    self.action_home()

def _ext_upgrade_home(self):
    s=self.state;lv=s["home_level"];need=lv*3;cost=lv*150
    if lv>=5:
        messagebox.showinfo("家园","家园已达到最高等级。");return
    if s["home_materials"]<need or s["gold"]<cost:
        messagebox.showwarning("材料不足",f"需要建材{need}份、金币{cost}。");return
    s["home_materials"]-=need;s["gold"]-=cost;s["home_level"]+=1
    self.log(f"🏡 家园升级到 Lv.{s['home_level']}！")
    _ext_save(self);self.action_home()

def _ext_cook(self):
    s=self.state
    if s["home_materials"]<1:
        messagebox.showwarning("材料不足","需要1份建材。");return
    s["home_materials"]-=1;s["home_meals"]+=1
    for key,c in s["companions"].items():
        if c.get("recruited"):
            c["current_hp"]=min(c["base_hp"],c.get("current_hp",c["base_hp"])+15)
            c["current_mp"]=min(c["base_mp"],c.get("current_mp",c["base_mp"])+10)
    for h in s["heroines"].values():
        if h.get("in_team"):
            h["current_hp"]=min(h["base_hp"],h.get("current_hp",h["base_hp"])+15)
            h["current_mp"]=min(h["base_mp"],h.get("current_mp",h["base_mp"])+10)
    s["hp"]=min(s["max_hp"],s["hp"]+25);s["mp"]=min(s["max_mp"],s["mp"]+15)
    self.log("🍲 烹饪完成，全队获得恢复效果。");_ext_save(self);self.action_home()

def _ext_home_rest(self):
    self.action_rest()
    s=self.state
    s["home_last_rest"]+=1
    for hid in s["affection"]: s["affection"][hid]=min(200,s["affection"][hid]+1)
    self.log("🏡 家园休息：全队恢复，女主好感+1。")
    _ext_save(self)

def _ext_bestiary(self):
    s=self.state;_ensure_extension_state(s)
    win,body=self._popup("怪物图鉴与收集",700,580)
    kills=sum(s["kill_counts"].values())
    tk.Label(body,text=f"累计击败：{kills} 只怪物。图鉴记录首次遭遇与击杀次数。",
             fg="#9ad4ff",bg="#1e1e2e",font=("微软雅黑",11)).pack(pady=8)
    for mid,m in MONSTERS.items():
        rec=s["bestiary"].get(mid,{})
        seen=rec.get("seen",0);k=rec.get("kills",0)
        desc=f"{m['name']}  |  基础HP {m['hp']}  攻击 {m['attack']}  |  遭遇 {seen} 次 / 击败 {k} 次"
        tk.Label(body,text=desc,anchor="w",fg="#eeeeee" if seen else "#777777",
                 bg="#1e1e2e",font=("微软雅黑",10)).pack(fill="x",padx=12,pady=2)

def _ext_dungeons(self):
    s=self.state;_ensure_extension_state(s)
    win,body=self._popup("副本与 Boss",600,500)
    tk.Label(body,text="副本首通奖励只领取一次。Boss战保留原战斗界面，胜利后记录副本进度。",
             fg="#9ad4ff",bg="#1e1e2e",wraplength=560).pack(padx=10,pady=8)
    for did,d in DUNGEONS.items():
        cleared=did in s["dungeons_cleared"]
        status="已通关" if cleared else f"推荐等级 Lv.{d['unlock_level']}"
        tk.Button(body,text=f"{d['name']} · {status} · Boss：{MONSTERS[d['boss']]['name']}",
                  command=lambda _id=did: _ext_enter_dungeon(self,_id),
                  bg="#3a3a52",fg="white").pack(fill="x",padx=10,pady=5)

def _ext_enter_dungeon(self,did):
    s=self.state;d=DUNGEONS[did]
    if s["level"]<d["unlock_level"]:
        messagebox.showwarning("等级不足",f"需要角色等级达到 {d['unlock_level']}。");return
    if did in s["dungeons_cleared"]:
        if not messagebox.askyesno("重复挑战","该副本已经通关，重复挑战不再发放首通奖励。继续吗？"):return
    s["active_dungeon"]=did
    mid=d["boss"]
    s["bestiary"][mid]["seen"]+=1
    self.log(f"🏰 进入副本【{d['name']}】，Boss：{MONSTERS[mid]['name']}！")
    self.start_battle(mid)

def _ext_achievements(self):
    s=self.state;_ensure_extension_state(s)
    _ext_check_achievements(self)
    win,body=self._popup("成就与称号",620,540)
    tk.Label(body,text=f"当前称号：{s['title']}",fg="#f5c542",bg="#1e1e2e",
             font=("微软雅黑",13,"bold")).pack(pady=8)
    for aid,(name,desc) in ACHIEVEMENT_DEFS.items():
        unlocked=aid in s["achievements"]
        tk.Label(body,text=f"{'🏆' if unlocked else '🔒'} {name}：{desc}",
                 anchor="w",fg="#f5c542" if unlocked else "#aaaaaa",
                 bg="#1e1e2e",font=("微软雅黑",10)).pack(fill="x",padx=12,pady=3)
    tk.Label(body,text="可用称号：",fg="#9ad4ff",bg="#1e1e2e").pack(anchor="w",padx=12,pady=(10,2))
    for title in s["titles_unlocked"]:
        tk.Button(body,text=f"使用称号：{title}",
                  command=lambda _t=title:_ext_set_title(self,_t),
                  bg="#3a3a52",fg="white").pack(fill="x",padx=10,pady=2)

def _ext_check_achievements(self):
    s=self.state;_ensure_extension_state(s)
    unlocked=[]
    if s["battle_wins"]>=1: unlocked.append("first_blood")
    if sum(s["kill_counts"].values())>=10: unlocked.append("hunter_10")
    if len({item_key_of(i) or i.get("name") for i in s["inventory"]})>=10: unlocked.append("collector_10")
    if sum(1 for c in s["companions"].values() if c.get("recruited"))>=3: unlocked.append("friend_3")
    if max(s["affection"].values() or [0])>=100: unlocked.append("affection_100")
    if len(s["dungeons_cleared"])>=3: unlocked.append("boss_3")
    if s["gold"]>=3000: unlocked.append("rich")
    if all(s.get(k,False) for k in SCENE_UNLOCK_KEY.values()): unlocked.append("world_tour")
    if s["home_level"]>=3: unlocked.append("home_owner")
    if s["ending"]: unlocked.append("ending")
    for aid in unlocked:
        if aid not in s["achievements"]:
            s["achievements"].append(aid)
            title=ACHIEVEMENT_DEFS[aid][0]
            if title not in s["titles_unlocked"]:s["titles_unlocked"].append(title)
            self.log(f"🏆 解锁成就：{title}")
    if s["achievements"] and s["title"]=="初来乍到":
        s["title"]=ACHIEVEMENT_DEFS[s["achievements"][0]][0]

def _ext_set_title(self,title):
    self.state["title"]=title
    self.log(f"🎖 佩戴称号：{title}")
    _ext_save(self)
    self.action_achievements()

def _ext_endings(self):
    s=self.state;_ensure_extension_state(s)
    win,body=self._popup("多结局路线",600,480)
    tk.Label(body,text="结局条件：击败魔王后按队伍、好感与探索进度决定结局；可在此查看并触发已满足的结局路线。",
             fg="#9ad4ff",bg="#1e1e2e",wraplength=560,justify="left").pack(padx=10,pady=8)
    endings=[
        ("和平结局","完成黑龙讨伐并击败魔王",s["kill_counts"].get("black_dragon",0)>=1),
        ("羁绊结局","任意女主好感达到100并击败魔王",max(s["affection"].values() or [0])>=100 and s["kill_counts"].get("demon",0)>=1),
        ("大陆守护者结局","通关至少3个副本并击败魔王",len(s["dungeons_cleared"])>=3 and s["kill_counts"].get("demon",0)>=1),
    ]
    for name,desc,ready in endings:
        tk.Button(body,text=f"{'可达成' if ready else '未满足'}：{name}（{desc}）",
                  state="normal" if ready else "disabled",
                  command=lambda _n=name:_ext_choose_ending(self,_n),
                  bg="#3a7d44" if ready else "#444444",fg="white").pack(fill="x",padx=10,pady=5)

def _ext_choose_ending(self,name):
    self.state["ending"]=name
    self.log(f"🌅 你达成了【{name}】！")
    _ext_check_achievements(self)
    _ext_save(self)
    messagebox.showinfo("结局",f"恭喜达成：{name}")
    self.action_achievements()

def _ext_extensions(self):
    s=self.state;_ensure_extension_state(s)
    win,body=self._popup("扩展玩法中心",650,600)
    items=[
        ("🗺 可视化世界地图",self.action_world_map),
        ("📜 完整任务系统",self.action_quests_extended),
        ("⚒ 装备强化与套装",self.action_equipment_upgrade),
        ("💞 伙伴剧情与好感事件",self.action_companion_story),
        ("🏡 家园与生活玩法",self.action_home),
        ("📚 怪物图鉴与收集",self.action_bestiary),
        ("🏰 副本与 Boss 机制",self.action_dungeons),
        ("🏆 成就与称号",self.action_achievements),
        ("🌅 多结局路线",self.action_endings),
    ]
    for label,fn in items:
        tk.Button(body,text=label,command=fn,bg="#3a3a52",fg="white",
                  font=("微软雅黑",11,"bold"),relief="flat").pack(fill="x",padx=12,pady=5)
RPGApp.action_extensions = _ext_extensions
RPGApp.action_equipment_upgrade = _ext_upgrade
RPGApp.action_companion_story = _ext_companion_story
RPGApp.action_home = _ext_home
RPGApp.action_bestiary = _ext_bestiary
RPGApp.action_dungeons = _ext_dungeons
RPGApp.action_achievements = _ext_achievements
RPGApp.action_endings = _ext_endings

# 战斗与探索钩子：统计图鉴、击杀、任务；加入暴击与状态效果。
_old_start_battle = RPGApp.start_battle
def _start_battle_extended(self, mid):
    _ensure_extension_state(self.state)
    rec=self.state["bestiary"].setdefault(mid,{"seen":0,"kills":0})
    rec["seen"]+=1
    _old_start_battle(self,mid)
    if self.battle:
        self.battle.setdefault("status_effects",[])
        self.battle.setdefault("phase",1)
RPGApp.start_battle = _start_battle_extended

_old_player_attack = RPGApp._battle_player_attack
def _player_attack_extended(self):
    if not self.battle:return _old_player_attack(self)
    atk,_,_=self.calc_total_stats()
    level=0
    for item in (self.state["equip"].get("weapon"), self.state["equip"].get("armor")):
        if item:
            level += int(item.get("upgrade_level",0))
    dmg=max(1,atk+level*2-random.randint(0,3))
    critical=random.random()<0.15
    if critical:
        dmg=int(dmg*1.8)
        self.state["critical_hits"]+=1
        self.log("💥 暴击！")
    self.battle["monster_hp"]-=dmg
    self.log(f"⚔ 你攻击，造成 {dmg} 伤害")
    self._update_mon_hp()
RPGApp._battle_player_attack = _player_attack_extended

_old_monster_turn = RPGApp._monster_turn
def _monster_turn_extended(self):
    if not self.battle:return
    b=self.battle
    m=b["monster"]
    # Boss阶段机制：血量低于一半时进入狂暴阶段，攻击提升
    if m.get("hp",0)>0 and b.get("monster_hp",0)<=m["hp"]//2 and not b.get("phase2"):
        b["phase2"]=True
        m["attack"]=int(m["attack"]*1.35)
        self.log(f"⚠️ {m['name']}进入狂暴阶段！攻击提升。")
    # 简单异常状态：中毒每回合造成少量伤害
    if b.get("poison_turns",0)>0:
        dmg=max(2,m["hp"]//15)
        b["monster_hp"]-=dmg
        b["poison_turns"]-=1
        self.log(f"☠️ 毒素发作，{m['name']}受到 {dmg} 点伤害。")
        self._update_mon_hp()
        if b["monster_hp"]<=0:
            self.root.after(200,self._battle_end_win);return
    _old_monster_turn(self)
RPGApp._monster_turn = _monster_turn_extended

_old_battle_end_win = RPGApp._battle_end_win
def _battle_end_win_extended(self):
    if not self.battle:return _old_battle_end_win(self)
    s=self.state;b=self.battle;mid=b["monster"].get("id")
    _ensure_extension_state(s)
    s["battle_wins"]+=1
    if mid:
        s["kill_counts"][mid]=s["kill_counts"].get(mid,0)+1
        s["bestiary"].setdefault(mid,{"seen":0,"kills":0})["kills"]+=1
        for qid,q in QUEST_DEFS.items():
            if q["kind"]==f"kill:{mid}":
                s["quest_progress"][qid]=min(q["goal"],s["quest_progress"].get(qid,0)+1)
    dungeon=s.get("active_dungeon")
    inventory_before=sum(1 for it in s["inventory"] if item_key_of(it)=="iron_ore")
    old_game_over=s.get("game_over",False)
    _old_battle_end_win(self)
    inventory_after=sum(1 for it in s["inventory"] if item_key_of(it)=="iron_ore")
    if inventory_after > inventory_before:
        s["quest_progress"]["ore_gather"] = min(
            QUEST_DEFS["ore_gather"]["goal"],
            s["quest_progress"].get("ore_gather",0) + inventory_after - inventory_before
        )
    # 如果本次是副本Boss胜利，登记首通奖励
    if dungeon and mid and DUNGEONS.get(dungeon,{}).get("boss")==mid:
        if dungeon not in s["dungeons_cleared"]:
            s["dungeons_cleared"].append(dungeon)
            d=DUNGEONS[dungeon]
            s["gold"]+=d["reward_gold"]
            item=d["reward_item"]
            if item in ITEMS:s["inventory"].append(make_item(item))
            self.log(f"🏰 首通奖励：金币+{d['reward_gold']}，获得 {ITEMS.get(item,{}).get('name',item)}")
        s.pop("active_dungeon",None)
    if mid == "demon":
        # 终局按此前旅程记录决定默认结局，同时保留手动查看其他可达结局的入口。
        if max(s["affection"].values() or [0]) >= 100:
            s["ending"] = "羁绊结局"
        elif len(s["dungeons_cleared"]) >= 3:
            s["ending"] = "大陆守护者结局"
        else:
            s["ending"] = "和平结局"
    _ext_check_achievements(self)
    _ext_save(self)
    if mid == "demon":
        try:
            final_frame = self.root.winfo_children()[-1]
            tk.Button(final_frame, text="查看结局与成就", font=("微软雅黑",12),
                      bg="#8e44ad", fg="white",
                      command=self.action_endings).pack(pady=8)
            tk.Button(final_frame, text="成就与称号", font=("微软雅黑",12),
                      bg="#3a3a52", fg="white",
                      command=self.action_achievements).pack(pady=4)
        except Exception:
            pass
RPGApp._battle_end_win = _battle_end_win_extended

_old_action_explore = RPGApp.action_explore
def _action_explore_extended(self):
    _ensure_extension_state(self.state)
    before=len(self.state["inventory"])
    _old_action_explore(self)
    # 每次探索有机会获得家园建材；兼容原有随机战斗逻辑
    if not self.in_battle and random.random()<0.18:
        gain=random.randint(1,2)
        self.state["home_materials"]+=gain
        self.log(f"🪵 你顺便收集到 {gain} 份家园建材。")
    # 更新世界解锁清单
    s=self.state
    for sid in ("forest_entrance","village"):
        if sid not in s["world_unlocked"]:s["world_unlocked"].append(sid)
    _ext_check_achievements(self)
RPGApp.action_explore = _action_explore_extended

# 修复：旧版洞穴探索给的是任务物品名“优质铁矿石”，而锻造/强化识别“铁矿石”。
# 继续保留任务物品，同时补充真正的材料，避免素材系统互相断开。
_old_explore_for_ore = RPGApp.action_explore
def _ore_compat_wrap(self):
    before=sum(1 for x in self.state["inventory"] if x.get("name")=="优质铁矿石")
    _old_explore_for_ore(self)
    after=sum(1 for x in self.state["inventory"] if x.get("name")=="优质铁矿石")
    if after>before and not any(item_key_of(x)=="iron_ore" for x in self.state["inventory"]):
        self.state["inventory"].append(make_item("iron_ore"))
        self.state["quest_progress"]["ore_gather"]=min(QUEST_DEFS["ore_gather"]["goal"],
            self.state["quest_progress"].get("ore_gather",0)+1)
RPGApp.action_explore = _ore_compat_wrap

# 原有NPC任务与新任务系统并行；月光花进度自动同步。
_old_moonflower_quest = RPGApp.action_explore
def _quest_progress_wrap(self):
    before=self.state.get("moonflower_count",0)
    _old_moonflower_quest(self)
    after=self.state.get("moonflower_count",0)
    if after>before:
        self.state["quest_progress"]["moonflower"]=min(3,after)
RPGApp.action_explore = _quest_progress_wrap

# 菜单扩展入口调用统一存档；旧存档读取时补全字段。
def _ext_open_map_from_button(self):
    self.action_world_map()
RPGApp.action_world_map = _ext_map

# 确保退出或存档前字段存在。原保存函数保留其交互，扩展字段随 state 一起序列化。
_old_action_save = RPGApp.action_save
def _action_save_extended(self):
    _ensure_extension_state(self.state)
    _old_action_save(self)
RPGApp.action_save = _action_save_extended

# 成就与图鉴等菜单按钮可直接从主界面扩展中心进入。


# 套装属性与强化等级纳入主角属性计算，避免只强化背包副本却未影响战斗。
_old_calc_total_stats = RPGApp.calc_total_stats
def _calc_total_stats_extended(self):
    atk, df, mh = _old_calc_total_stats(self)
    s=self.state
    equipped=[]
    for slot in ("weapon","armor"):
        it=s.get("equip",{}).get(slot)
        if it:
            key=item_key_of(it)
            equipped.append(key)
            lv=int(it.get("upgrade_level",s.get("equipment_upgrade",{}).get(key,0)))
            if slot=="weapon": atk += lv*2
            else: df += lv*2
    for name,bonus in SET_BONUSES.items():
        if bonus["items"].issubset(set(equipped)):
            atk+=bonus["atk"];df+=bonus["def"]
    return atk,df,mh
RPGApp.calc_total_stats = _calc_total_stats_extended

# 让探索地图解锁记录与原有NPC解锁字段保持一致。
_old_go_scene = RPGApp._go_scene
def _go_scene_extended(self,sid,win):
    if win is not None:
        _old_go_scene(self,sid,win)
    else:
        self.state["location"]=sid
        self.log(f"🚶 你来到了【{SCENES[sid]['name']}】")
        self.refresh_status()
    _ensure_extension_state(self.state)
    if sid not in self.state["world_unlocked"]:
        self.state["world_unlocked"].append(sid)
RPGApp._go_scene = _go_scene_extended

# 给玩家攻击附加少量中毒机会，让异常状态成为可见的战斗机制。
_old_player_attack_ext2 = RPGApp._battle_player_attack
def _player_attack_poison(self):
    _old_player_attack_ext2(self)
    if self.battle and self.battle.get("monster_hp",0)>0 and random.random()<0.08:
        self.battle["poison_turns"]=3
        self.log("☠️ 你触发了毒刃效果，敌人中毒3回合！")
RPGApp._battle_player_attack = _player_attack_poison



# ============================================================
#                      五、启动
# =====================================a=======================
if __name__ == "__main__":
    root = tk.Tk()
    app = RPGApp(root)
    root.mainloop()