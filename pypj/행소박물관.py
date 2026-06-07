import os

from graphics import *


WIDTH = 520
HEIGHT = 720
BG = color_rgb(238, 242, 246)
RED = color_rgb(216, 40, 40)
DARK_RED = color_rgb(145, 20, 28)
PANEL = color_rgb(253, 253, 249)
INK = color_rgb(35, 35, 35)
SOFT = color_rgb(248, 214, 108)
BLUE = color_rgb(71, 142, 198)
GREEN = color_rgb(84, 156, 112)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(BASE_DIR, "keimyung_logo.png")
SMALL_LOGO_PATH = os.path.join(BASE_DIR, "keimyung_logo_small.png")
BISA_MARK_PATH = os.path.join(BASE_DIR, "bisa_mark.png")
BISA_MARK_LARGE_PATH = os.path.join(BASE_DIR, "bisa_mark_large.png")
BISA_STATUE_PATH = os.path.join(BASE_DIR, "bisa_statue.png")
ACTIVE_SCROLL = None
WHEEL_BOUND = False


ARTIFACTS = [
    {
        "no": "001",
        "name": "용문 자수 흉배",
        "feature": "용 무늬 자수",
        "period": "조선 후기",
        "type": "복식 장식",
        "color": color_rgb(101, 176, 165),
        "image": os.path.join(BASE_DIR, "artifact_1.png"),
        "large_image": os.path.join(BASE_DIR, "artifact_1_large.png"),
        "desc": "왕실 복식에 쓰인 흉배로, 둥근 판 위에 용 무늬가 정교하게 수놓아져 있습니다. 용은 권위와 위엄을 상징하며 조선 후기 왕실 문화를 보여 주는 자료입니다.",
        "detail_desc": (
            "용보수판이란 자수를 놓기 위한 밑그림인 용무늬를 새겨 넣은 나무판을 말합니다. "
            "특히 원형의 용무늬는 왕과 왕세자가 입는 곤룡포의 가슴, 등, 양 어깨에 장식되며, "
            "흉배와 구별하여 보라 불렀습니다. 오른쪽을 바라보고 있는 용의 얼굴은 비교적 작은 편이며, "
            "비늘이 새겨진 몸통은 둥근 판을 따라 둥글게 말려 있고 두 발의 발톱은 다섯 개입니다. "
            "용의 큰 얼굴이 앞을 바로보고 있는 일반적인 용보와는 차이가 있습니다. "
            "금실로 용을 수놓은 용보는 정면을 바라보고 있으면 네 개의 발톱을 가졌습니다."
        ),
    },
    {
        "no": "002",
        "name": "흑칠 사군자문 필통",
        "feature": "사군자 무늬",
        "period": "조선 후기",
        "type": "필통",
        "color": color_rgb(220, 174, 64),
        "image": os.path.join(BASE_DIR, "artifact_2.png"),
        "large_image": os.path.join(BASE_DIR, "artifact_2_large.png"),
        "desc": "검은 칠을 한 필통에 매화, 난초, 국화, 대나무 같은 사군자 무늬를 장식한 문방구입니다. 선비의 취향과 학문 생활을 엿볼 수 있습니다.",
        "detail_desc": (
            "단단한 흑철 소재에 선비의 절개와 지조를 상징하는 매화·난초·국화·대나무의 "
            "사군자를 정교하게 새겨 넣은 문방사우 및 장식용 소품입니다. "
            "중후한 금속의 질감과 전통적인 예술미가 조화를 이루어, 책상 위를 고급스럽게 꾸며주는 "
            "인테리어 오브제나 서예·동양화용 붓 보관함으로 활용됩니다."
        ),
    },
    {
        "no": "003",
        "name": "청자 초화문 완",
        "feature": "초화문 장식",
        "period": "고려 시대",
        "type": "청자 그릇",
        "color": color_rgb(244, 244, 235),
        "image": os.path.join(BASE_DIR, "artifact_3.png"),
        "large_image": os.path.join(BASE_DIR, "artifact_3_large.png"),
        "desc": "고려 시대 청자 그릇으로 안쪽에 풀과 꽃을 닮은 초화문이 장식되어 있습니다. 은은한 비색과 섬세한 문양이 고려 청자의 아름다움을 보여 줍니다.",
        "detail_desc": (
            "봉황 무늬에는 왕족을 의미한 구름 사이로 날고 있는 봉황을 새긴 후 "
            "또 다른 문양과 구름을 함께 구사했습니다. 봉황은 왕족과 귀족의 권위로 사용되었으며 "
            "흉에 대한 안정감과 나라의 번영을 바라는 소망이 담겨 있다는 해석도 있습니다."
        ),
    },
    {
        "no": "004",
        "name": "빗살무늬 깊은 바리",
        "feature": "빗살무늬",
        "period": "신석기 시대",
        "type": "토기",
        "color": color_rgb(238, 198, 55),
        "image": os.path.join(BASE_DIR, "artifact_4.png"),
        "large_image": os.path.join(BASE_DIR, "artifact_4_large.png"),
        "desc": "신석기 시대에 사용한 깊은 토기입니다. 겉면에 빗살처럼 반복되는 무늬가 새겨져 있으며, 음식을 저장하거나 조리하는 데 쓰였습니다.",
        "detail_desc": "빗살무늬 깊은 바리는 신석기 시대 생활을 알려 주는 대표적인 토기입니다. 깊은 형태는 저장과 조리에 알맞고, 겉면의 반복 무늬는 장식성과 생활 문화를 함께 보여 줍니다.",
    },
    {
        "no": "005",
        "name": "봉황문 베갯모",
        "feature": "봉황 자수",
        "period": "조선 후기",
        "type": "생활 공예",
        "color": color_rgb(176, 104, 61),
        "image": os.path.join(BASE_DIR, "artifact_5.png"),
        "large_image": os.path.join(BASE_DIR, "artifact_5_large.png"),
        "desc": "베개의 양 끝을 장식하던 베갯모입니다. 붉은 바탕에 봉황 무늬가 수놓아져 있으며, 길상과 아름다움을 담은 조선 후기 생활 공예품입니다.",
        "detail_desc": (
            "베개의 양 끝에 대는 꾸밈새로 원형의 나무판 위에 붉은 색 견을 대어 "
            "암수 한 쌍의 봉황이 일곱 마리의 새끼를 거느리고 있는 모습을 수놓았습니다. "
            "가장자리에는 아(亞)자 무늬로 장식하였습니다. 새끼를 포함하여 모두 아홉 마리의 봉황이 되는데 "
            "이러한 베개를 구봉침(九鳳枕)이라 하며 주로 신혼부부가 사용하였습니다. "
            "이 베갯모에는 자식을 많이 낳고 행복한 가정이 영원히 계속되기를 바라는 마음이 담겨 있습니다."
        ),
    },
    {
        "no": "006",
        "name": "청화백자 운룡문 잔",
        "feature": "구름과 용 무늬",
        "period": "조선 후기",
        "type": "백자 잔",
        "color": color_rgb(225, 205, 158),
        "image": os.path.join(BASE_DIR, "artifact_6.png"),
        "large_image": os.path.join(BASE_DIR, "artifact_6_large.png"),
        "desc": "흰 백자 잔에 푸른 안료로 구름과 용 무늬를 그린 유물입니다. 용 문양은 권위와 길상을 상징하며 조선 후기 도자기의 멋을 보여 줍니다.",
        "detail_desc": (
            "청화백자 운룡문 찻잔은 순백의 백자 위에 코발트 안료로 용과 구름 문양을 그린 전통 도자기입니다. "
            "푸른색 문양과 흰 바탕의 조화가 아름다우며, 용은 권위와 힘을, 구름은 길상과 번영을 상징합니다. "
            "또한 섬세한 필선과 부드러운 곡선이 특징으로, 조선 백자의 단아한 아름다움과 청화 장식의 화려함을 함께 보여주는 작품입니다."
        ),
    },
]


class Button:
    def __init__(self, x1, y1, x2, y2, label, fill=PANEL, size=14):
        self.bounds = (x1, y1, x2, y2)
        self.label = label
        self.fill = fill
        self.size = size
        self.items = []

    def draw(self, win):
        x1, y1, x2, y2 = self.bounds
        rect = Rectangle(Point(x1, y1), Point(x2, y2))
        rect.setFill(self.fill)
        rect.setOutline(INK)
        rect.setWidth(3)
        text = Text(Point((x1 + x2) / 2, (y1 + y2) / 2), self.label)
        text.setSize(self.size)
        text.setStyle("bold")
        text.setTextColor(INK)
        rect.draw(win)
        text.draw(win)
        self.items = [rect, text]

    def contains(self, point):
        x1, y1, x2, y2 = self.bounds
        return x1 <= point.getX() <= x2 and y1 <= point.getY() <= y2

    def undraw(self):
        for item in self.items:
            item.undraw()


def draw_text(win, x, y, text, size=13, style="normal", color=INK):
    label = Text(Point(x, y), text)
    label.setSize(size)
    label.setStyle(style)
    label.setTextColor(color)
    label.draw(win)
    return label


def refresh():
    try:
        update()
    except Exception:
        pass


def draw_phone(win):
    body = Polygon(
        Point(18, 35),
        Point(78, 35),
        Point(110, 18),
        Point(410, 18),
        Point(442, 35),
        Point(502, 35),
        Point(482, 702),
        Point(38, 702),
    )
    body.setFill(color_rgb(226, 30, 42))
    body.setOutline(INK)
    body.setWidth(4)
    body.draw(win)

    left_grip = Polygon(Point(18, 145), Point(0, 175), Point(18, 205))
    left_grip.setFill(color_rgb(180, 20, 34))
    left_grip.setOutline(INK)
    left_grip.setWidth(3)
    left_grip.draw(win)

    right_grip = Polygon(Point(502, 145), Point(520, 175), Point(502, 205))
    right_grip.setFill(color_rgb(180, 20, 34))
    right_grip.setOutline(INK)
    right_grip.setWidth(3)
    right_grip.draw(win)

    eye_left = Circle(Point(215, 33), 24)
    eye_left.setFill(color_rgb(248, 245, 234))
    eye_left.setOutline(INK)
    eye_left.setWidth(3)
    eye_left.draw(win)
    pupil_left = Circle(Point(223, 28), 9)
    pupil_left.setFill(color_rgb(36, 72, 112))
    pupil_left.draw(win)

    eye_right = Circle(Point(305, 33), 24)
    eye_right.setFill(color_rgb(248, 245, 234))
    eye_right.setOutline(INK)
    eye_right.setWidth(3)
    eye_right.draw(win)
    pupil_right = Circle(Point(297, 28), 9)
    pupil_right.setFill(color_rgb(36, 72, 112))
    pupil_right.draw(win)

    screen = Rectangle(Point(42, 72), Point(WIDTH - 42, HEIGHT - 40))
    screen.setFill(color_rgb(69, 178, 220))
    screen.setOutline(INK)
    screen.setWidth(3)
    screen.draw(win)

    for x in range(58, 462, 34):
        for y in range(92, 660, 34):
            dot = Circle(Point(x, y), 4)
            dot.setFill(color_rgb(35, 134, 192))
            dot.setOutline(color_rgb(35, 134, 192))
            dot.draw(win)

    for x in range(70, 450, 42):
        for y in range(110, 650, 42):
            line = Line(Point(x, y), Point(x + 16, y + 16))
            line.setFill(color_rgb(26, 120, 182))
            line.setWidth(3)
            line.draw(win)

    shine = Polygon(Point(64, 560), Point(398, 72), Point(455, 72), Point(118, 662))
    shine.setFill(color_rgb(223, 250, 255))
    shine.setOutline(color_rgb(223, 250, 255))
    shine.draw(win)

    inner = Rectangle(Point(52, 92), Point(WIDTH - 52, HEIGHT - 60))
    inner.setFill(color_rgb(248, 253, 255))
    inner.setOutline(color_rgb(28, 84, 128))
    inner.setWidth(2)
    inner.draw(win)

    light = Circle(Point(WIDTH / 2, 52), 7)
    light.setFill(color_rgb(70, 70, 70))
    light.draw(win)

    return [body, screen, light]


def clear(win):
    for item in win.items[:]:
        item.undraw()


def wrapped_lines(text, max_len):
    words = text.split()
    lines = []
    line = ""
    for word in words:
        if len(word) > max_len:
            if line:
                lines.append(line)
                line = ""
            for i in range(0, len(word), max_len):
                chunk = word[i:i + max_len]
                if len(chunk) == max_len:
                    lines.append(chunk)
                else:
                    line = chunk
            continue
        next_line = word if line == "" else line + " " + word
        if len(next_line) > max_len:
            lines.append(line)
            line = word
        else:
            line = next_line
    if line:
        lines.append(line)
    return lines


class ScrollText:
    def __init__(self, win, lines, x, y, gap=32, visible_count=3, clear_bounds=None):
        self.win = win
        self.lines = lines
        self.x = x
        self.y = y
        self.gap = gap
        self.visible_count = visible_count
        self.clear_bounds = clear_bounds
        self.offset = 0
        self.items = []

    def draw(self):
        self.clear()
        if self.clear_bounds is not None:
            x1, y1, x2, y2 = self.clear_bounds
            cover = Rectangle(Point(x1, y1), Point(x2, y2))
            cover.setFill(color_rgb(255, 255, 255))
            cover.setOutline(color_rgb(255, 255, 255))
            cover.draw(self.win)
            self.items.append(cover)
        visible = self.lines[self.offset:self.offset + self.visible_count]
        for i, line in enumerate(visible):
            self.items.append(draw_text(self.win, self.x, self.y + i * self.gap, line, 12))
        refresh()

    def clear(self):
        for item in self.items:
            item.undraw()
        self.items = []

    def scroll(self, amount):
        max_offset = max(0, len(self.lines) - self.visible_count)
        self.offset = max(0, min(max_offset, self.offset + amount))
        self.draw()


def bind_mouse_wheel(win):
    global WHEEL_BOUND
    if WHEEL_BOUND:
        return

    def on_wheel(event):
        if ACTIVE_SCROLL is None:
            return
        if hasattr(event, "num") and event.num == 4:
            ACTIVE_SCROLL.scroll(-1)
        elif hasattr(event, "num") and event.num == 5:
            ACTIVE_SCROLL.scroll(1)
        elif getattr(event, "delta", 0) > 0:
            ACTIVE_SCROLL.scroll(-1)
        else:
            ACTIVE_SCROLL.scroll(1)

    try:
        win.master.bind("<MouseWheel>", on_wheel)
        win.master.bind("<Button-4>", on_wheel)
        win.master.bind("<Button-5>", on_wheel)
        WHEEL_BOUND = True
    except Exception:
        pass


def draw_artifact_icon(win, artifact, cx, cy, scale=1.0):
    name = artifact["name"]
    color = artifact["color"]

    if "청자" in name:
        top = Oval(Point(cx - 28 * scale, cy - 52 * scale), Point(cx + 28 * scale, cy - 22 * scale))
        body = Oval(Point(cx - 54 * scale, cy - 35 * scale), Point(cx + 54 * scale, cy + 58 * scale))
        neck = Rectangle(Point(cx - 19 * scale, cy - 52 * scale), Point(cx + 19 * scale, cy - 22 * scale))
        for obj in [body, neck, top]:
            obj.setFill(color)
            obj.setOutline(INK)
            obj.setWidth(2)
            obj.draw(win)
        draw_text(win, cx, cy + 2 * scale, "학", int(18 * scale), "bold", color_rgb(245, 255, 250))
    elif "반가사유상" in name:
        head = Circle(Point(cx, cy - 43 * scale), 22 * scale)
        body = Oval(Point(cx - 34 * scale, cy - 25 * scale), Point(cx + 34 * scale, cy + 48 * scale))
        leg = Line(Point(cx - 10 * scale, cy + 25 * scale), Point(cx + 48 * scale, cy + 8 * scale))
        arm = Line(Point(cx + 10 * scale, cy - 16 * scale), Point(cx + 34 * scale, cy - 33 * scale))
        for obj in [body, head]:
            obj.setFill(color)
            obj.setOutline(INK)
            obj.setWidth(2)
            obj.draw(win)
        for obj in [leg, arm]:
            obj.setWidth(5)
            obj.draw(win)
    elif "달항아리" in name:
        jar = Circle(Point(cx, cy + 2 * scale), 58 * scale)
        lip = Oval(Point(cx - 24 * scale, cy - 58 * scale), Point(cx + 24 * scale, cy - 34 * scale))
        jar.setFill(color)
        lip.setFill(color_rgb(255, 255, 250))
        for obj in [jar, lip]:
            obj.setOutline(INK)
            obj.setWidth(2)
            obj.draw(win)
        shine = Circle(Point(cx - 20 * scale, cy - 10 * scale), 10 * scale)
        shine.setFill(color_rgb(255, 255, 255))
        shine.setOutline(color_rgb(230, 230, 220))
        shine.draw(win)
    elif "금관" in name:
        base = Rectangle(Point(cx - 52 * scale, cy + 10 * scale), Point(cx + 52 * scale, cy + 45 * scale))
        base.setFill(color)
        base.setOutline(INK)
        base.setWidth(2)
        base.draw(win)
        for dx in [-34, 0, 34]:
            stem = Line(Point(cx + dx * scale, cy + 10 * scale), Point(cx + dx * scale, cy - 58 * scale))
            stem.setWidth(5)
            stem.setFill(color)
            stem.draw(win)
            for side in [-1, 1]:
                branch = Line(
                    Point(cx + dx * scale, cy - 28 * scale),
                    Point(cx + (dx + side * 18) * scale, cy - 45 * scale),
                )
                branch.setWidth(4)
                branch.setFill(color)
                branch.draw(win)
    elif "토기" in name:
        pot = Polygon(
            Point(cx - 52 * scale, cy - 48 * scale),
            Point(cx + 52 * scale, cy - 48 * scale),
            Point(cx + 32 * scale, cy + 58 * scale),
            Point(cx - 32 * scale, cy + 58 * scale),
        )
        pot.setFill(color)
        pot.setOutline(INK)
        pot.setWidth(2)
        pot.draw(win)
        for i in range(5):
            y = cy - 30 * scale + i * 18 * scale
            line = Line(Point(cx - 35 * scale, y), Point(cx + 35 * scale, y + 10 * scale))
            line.setWidth(2)
            line.draw(win)
    else:
        page = Rectangle(Point(cx - 48 * scale, cy - 58 * scale), Point(cx + 48 * scale, cy + 58 * scale))
        page.setFill(color)
        page.setOutline(INK)
        page.setWidth(2)
        page.draw(win)
        for i, letter in enumerate(["ㅎ", "ㅁ", "ㅈ", "ㅇ"]):
            draw_text(win, cx - 22 * scale + i * 15 * scale, cy - 15 * scale, letter, int(15 * scale), "bold")
        for i in range(4):
            line = Line(Point(cx - 30 * scale, cy + (8 + i * 14) * scale), Point(cx + 30 * scale, cy + (8 + i * 14) * scale))
            line.setWidth(2)
            line.draw(win)


def start_screen(win):
    global ACTIVE_SCROLL
    ACTIVE_SCROLL = None
    clear(win)
    draw_phone(win)
    draw_text(win, 260, 135, "HAENGSO DEX", 20, "bold", DARK_RED)
    draw_text(win, 260, 178, "행소박물관 유물 도감", 20, "bold")
    logo = Image(Point(260, 320), LOGO_PATH)
    logo.draw(win)
    bisa = Button(210, 435, 310, 470, "비사", PANEL, 13)
    start = Button(120, 485, 400, 565, "유물", SOFT, 22)
    quit_btn = Button(72, 600, 165, 645, "종료", PANEL, 14)
    bisa.draw(win)
    start.draw(win)
    quit_btn.draw(win)
    refresh()
    return start, quit_btn, bisa


def menu_screen(win):
    global ACTIVE_SCROLL
    ACTIVE_SCROLL = None
    clear(win)
    draw_phone(win)
    title = Rectangle(Point(105, 88), Point(415, 155))
    title.setFill(color_rgb(255, 255, 255))
    title.setOutline(INK)
    title.setWidth(3)
    title.draw(win)
    draw_text(win, 260, 122, "유물", 22, "bold")
    draw_text(win, 260, 188, "6개의 유물을 선택해 보세요", 13, "bold", DARK_RED)

    buttons = []
    positions = [(75, 230), (210, 230), (345, 230), (75, 370), (210, 370), (345, 370)]
    for i, (x, y) in enumerate(positions):
        rect = Button(x, y, x + 100, y + 100, ARTIFACTS[i]["no"], color_rgb(255, 247, 218), 17)
        rect.draw(win)
        draw_text(win, x + 50, y + 118, ARTIFACTS[i]["type"], 10, "bold")
        buttons.append(rect)

    back = Button(72, 600, 165, 645, "이전", PANEL, 14)
    back.draw(win)
    refresh()
    return buttons, back


def detail_screen(win, artifact):
    global ACTIVE_SCROLL
    clear(win)
    draw_phone(win)

    image_box = Rectangle(Point(70, 95), Point(240, 265))
    image_box.setFill(color_rgb(255, 255, 255))
    image_box.setOutline(INK)
    image_box.setWidth(3)
    image_box.draw(win)
    artifact_image = Image(Point(155, 180), artifact["image"])
    artifact_image.draw(win)
    image_area = Button(70, 95, 240, 265, "", PANEL, 1)
    detail_btn = Button(90, 292, 220, 327, "상세 설명보기", SOFT, 10)
    detail_btn.draw(win)

    info_x = 355
    draw_text(win, info_x, 108, "이름", 11, "bold")
    draw_text(win, info_x, 134, artifact["name"], 9, "bold", DARK_RED)
    draw_text(win, info_x, 170, "특징", 11, "bold")
    draw_text(win, info_x, 196, artifact["feature"], 10)
    draw_text(win, info_x, 232, "상징", 11, "bold")
    draw_text(win, info_x, 258, artifact["period"], 10)
    draw_text(win, info_x, 294, "외형", 11, "bold")
    draw_text(win, info_x, 320, artifact["type"], 10)

    desc_box = Rectangle(Point(70, 360), Point(410, 565))
    desc_box.setFill(color_rgb(255, 255, 255))
    desc_box.setOutline(INK)
    desc_box.setWidth(3)
    desc_box.draw(win)
    draw_text(win, 240, 392, "설명", 15, "bold")

    long_desc = (
        artifact["desc"] + " "
        "박물관에서 유물을 살펴볼 때는 모양, 무늬, 쓰임새를 함께 보면 더 쉽게 이해할 수 있습니다. "
        "이 유물은 당시 사람들의 생활과 문화를 알려 주는 중요한 자료입니다."
    )
    ACTIVE_SCROLL = ScrollText(
        win,
        wrapped_lines(long_desc, 12),
        240,
        440,
        32,
        3,
        (90, 415, 390, 548),
    )
    ACTIVE_SCROLL.draw()
    up_btn = Button(420, 415, 448, 445, "▲", PANEL, 10)
    down_btn = Button(420, 523, 448, 553, "▼", PANEL, 10)
    up_btn.draw(win)
    down_btn.draw(win)

    back = Button(72, 600, 165, 645, "이전", PANEL, 14)
    back.draw(win)
    refresh()
    return back, up_btn, down_btn, image_area, detail_btn


def bisa_screen(win, image_index=0):
    global ACTIVE_SCROLL
    clear(win)
    draw_phone(win)

    image_box = Rectangle(Point(65, 88), Point(235, 275))
    image_box.setFill(color_rgb(255, 255, 255))
    image_box.setOutline(INK)
    image_box.setWidth(3)
    image_box.draw(win)
    bisa_images = [SMALL_LOGO_PATH, BISA_MARK_PATH]
    logo = Image(Point(150, 180), bisa_images[image_index % len(bisa_images)])
    logo.draw(win)
    image_area = Button(65, 88, 235, 275, "", PANEL, 1)
    next_image_btn = Button(203, 158, 229, 202, "▶", PANEL, 10)
    next_image_btn.draw(win)
    statue_btn = Button(98, 292, 202, 327, "비사상 보기", SOFT, 11)
    statue_btn.draw(win)

    info_x = 355
    draw_text(win, info_x, 105, "이름", 11, "bold")
    draw_text(win, info_x, 132, "비사(飛獅)", 10, "bold", DARK_RED)
    draw_text(win, info_x, 195, "특징", 11, "bold")
    draw_text(win, info_x, 222, "사자와 날개 형상", 10)
    draw_text(win, info_x, 285, "상징", 11, "bold")
    draw_text(win, info_x, 312, "도전 정신과 개척 정신", 10)

    desc_box = Rectangle(Point(65, 405), Point(410, 585))
    desc_box.setFill(color_rgb(255, 255, 255))
    desc_box.setOutline(INK)
    desc_box.setWidth(3)
    desc_box.draw(win)
    draw_text(win, 238, 435, "설명", 15, "bold")

    bisa_desc = (
        "비사는 계명대학교를 상징하는 상징물로, 사자의 용맹함과 날개의 자유로움을 "
        "결합한 형상을 하고 있습니다. 이는 진리를 향한 도전 정신과 높은 이상, "
        "창의적인 사고를 상징하며 계명인의 개척 정신을 나타냅니다."
    )
    lines = wrapped_lines(bisa_desc, 12)
    scroll_lines = []
    for line in lines:
        scroll_lines.append(line)
    ACTIVE_SCROLL = ScrollText(
        win,
        scroll_lines,
        238,
        485,
        32,
        3,
        (85, 458, 390, 570),
    )
    ACTIVE_SCROLL.draw()
    up_btn = Button(420, 463, 448, 493, "▲", PANEL, 10)
    down_btn = Button(420, 542, 448, 572, "▼", PANEL, 10)
    up_btn.draw(win)
    down_btn.draw(win)

    back = Button(72, 600, 165, 645, "이전", PANEL, 14)
    back.draw(win)
    refresh()
    return back, up_btn, down_btn, statue_btn, next_image_btn, image_area


def draw_bisa_popup(win):
    global ACTIVE_SCROLL
    ACTIVE_SCROLL = None

    popup = Rectangle(Point(42, 72), Point(478, 630))
    popup.setFill(color_rgb(255, 255, 255))
    popup.setOutline(INK)
    popup.setWidth(4)
    popup.draw(win)

    title = draw_text(win, 260, 110, "비사상", 18, "bold", DARK_RED)
    photo_box = Rectangle(Point(65, 145), Point(455, 405))
    photo_box.setFill(color_rgb(255, 255, 255))
    photo_box.setOutline(INK)
    photo_box.setWidth(2)
    photo_box.draw(win)
    photo = Image(Point(260, 275), BISA_STATUE_PATH)
    photo.draw(win)

    desc = [
        "비사는 계명대학교의 상징동물입니다.",
        "행소박물관 앞쪽 비사상은 학교 안을 향해",
        "계명의 사명과 과제를 돌아보는 자아성찰을 뜻합니다.",
        "뒤쪽 비사상은 학교 밖을 향해",
        "학문적 자유와 행정적 자립을 지키려는",
        "계명인의 굳은 의지를 나타냅니다.",
    ]
    y = 448
    texts = [title]
    for line in desc:
        texts.append(draw_text(win, 260, y, line, 11))
        y += 24

    close_btn = Button(382, 88, 452, 124, "나가기", PANEL, 11)
    close_btn.draw(win)
    refresh()
    return close_btn


def draw_bisa_mark_popup(win):
    global ACTIVE_SCROLL
    ACTIVE_SCROLL = None

    popup = Rectangle(Point(42, 72), Point(478, 630))
    popup.setFill(color_rgb(255, 255, 255))
    popup.setOutline(INK)
    popup.setWidth(4)
    popup.draw(win)

    draw_text(win, 260, 112, "비사", 18, "bold", DARK_RED)
    photo_box = Rectangle(Point(95, 155), Point(425, 485))
    photo_box.setFill(color_rgb(255, 255, 255))
    photo_box.setOutline(INK)
    photo_box.setWidth(2)
    photo_box.draw(win)
    photo = Image(Point(260, 320), BISA_MARK_LARGE_PATH)
    photo.draw(win)

    draw_text(win, 260, 535, "비사 이미지를 크게 본 화면입니다.", 12)

    close_btn = Button(382, 88, 452, 124, "나가기", PANEL, 11)
    close_btn.draw(win)
    refresh()
    return close_btn


def draw_artifact_popup(win, artifact):
    global ACTIVE_SCROLL
    ACTIVE_SCROLL = None

    popup = Rectangle(Point(42, 72), Point(478, 630))
    popup.setFill(color_rgb(255, 255, 255))
    popup.setOutline(INK)
    popup.setWidth(4)
    popup.draw(win)

    draw_text(win, 260, 112, artifact["name"], 15, "bold", DARK_RED)
    photo_box = Rectangle(Point(95, 155), Point(425, 485))
    photo_box.setFill(color_rgb(255, 255, 255))
    photo_box.setOutline(INK)
    photo_box.setWidth(2)
    photo_box.draw(win)
    photo = Image(Point(260, 320), artifact["large_image"])
    photo.draw(win)

    draw_text(win, 260, 535, "유물 사진을 크게 본 화면입니다.", 12)

    close_btn = Button(382, 88, 452, 124, "나가기", PANEL, 11)
    close_btn.draw(win)
    refresh()
    return close_btn


def draw_artifact_detail_popup(win, artifact):
    global ACTIVE_SCROLL

    popup = Rectangle(Point(42, 72), Point(478, 630))
    popup.setFill(color_rgb(255, 255, 255))
    popup.setOutline(INK)
    popup.setWidth(4)
    popup.draw(win)

    draw_text(win, 260, 112, artifact["name"], 15, "bold", DARK_RED)
    text_box = Rectangle(Point(72, 150), Point(420, 565))
    text_box.setFill(color_rgb(255, 255, 255))
    text_box.setOutline(INK)
    text_box.setWidth(2)
    text_box.draw(win)
    draw_text(win, 246, 182, "상세 설명", 15, "bold")

    ACTIVE_SCROLL = ScrollText(
        win,
        wrapped_lines(artifact["detail_desc"], 16),
        246,
        230,
        32,
        9,
        (92, 205, 400, 548),
    )
    ACTIVE_SCROLL.draw()

    up_btn = Button(428, 240, 456, 270, "▲", PANEL, 10)
    down_btn = Button(428, 515, 456, 545, "▼", PANEL, 10)
    up_btn.draw(win)
    down_btn.draw(win)

    close_btn = Button(382, 88, 452, 124, "나가기", PANEL, 11)
    close_btn.draw(win)
    refresh()
    return close_btn, up_btn, down_btn


def main():
    win = GraphWin("행소박물관 유물 도감", WIDTH, HEIGHT, autoflush=False)
    win.setBackground(BG)
    bind_mouse_wheel(win)

    screen = "start"
    start_btn, quit_btn, bisa_btn = start_screen(win)
    menu_buttons = []
    back_btn = None
    scroll_up_btn = None
    scroll_down_btn = None
    detail_image_btn = None
    detail_text_btn = None
    current_artifact = None
    statue_btn = None
    next_image_btn = None
    image_area_btn = None
    bisa_image_index = 0
    popup_close_btn = None
    popup_up_btn = None
    popup_down_btn = None

    while True:
        click = win.getMouse()

        if screen == "start":
            if start_btn.contains(click):
                menu_buttons, back_btn = menu_screen(win)
                screen = "menu"
            elif bisa_btn.contains(click):
                bisa_image_index = 0
                back_btn, scroll_up_btn, scroll_down_btn, statue_btn, next_image_btn, image_area_btn = bisa_screen(win, bisa_image_index)
                screen = "bisa"
            elif quit_btn.contains(click):
                break

        elif screen == "menu":
            if back_btn.contains(click):
                start_btn, quit_btn, bisa_btn = start_screen(win)
                screen = "start"
            else:
                for i, button in enumerate(menu_buttons):
                    if button.contains(click):
                        current_artifact = ARTIFACTS[i]
                        back_btn, scroll_up_btn, scroll_down_btn, detail_image_btn, detail_text_btn = detail_screen(win, current_artifact)
                        screen = "detail"
                        break

        elif screen == "detail":
            if popup_close_btn is not None:
                if popup_close_btn.contains(click):
                    back_btn, scroll_up_btn, scroll_down_btn, detail_image_btn, detail_text_btn = detail_screen(win, current_artifact)
                    popup_close_btn = None
                    popup_up_btn = None
                    popup_down_btn = None
                elif popup_up_btn is not None and popup_up_btn.contains(click) and ACTIVE_SCROLL is not None:
                    ACTIVE_SCROLL.scroll(-1)
                elif popup_down_btn is not None and popup_down_btn.contains(click) and ACTIVE_SCROLL is not None:
                    ACTIVE_SCROLL.scroll(1)
                continue

            if back_btn.contains(click):
                menu_buttons, back_btn = menu_screen(win)
                screen = "menu"
            elif detail_image_btn.contains(click):
                popup_close_btn = draw_artifact_popup(win, current_artifact)
                popup_up_btn = None
                popup_down_btn = None
            elif detail_text_btn.contains(click):
                popup_close_btn, popup_up_btn, popup_down_btn = draw_artifact_detail_popup(win, current_artifact)
            elif scroll_up_btn.contains(click) and ACTIVE_SCROLL is not None:
                ACTIVE_SCROLL.scroll(-1)
            elif scroll_down_btn.contains(click) and ACTIVE_SCROLL is not None:
                ACTIVE_SCROLL.scroll(1)

        elif screen == "bisa":
            if popup_close_btn is not None:
                if popup_close_btn.contains(click):
                    back_btn, scroll_up_btn, scroll_down_btn, statue_btn, next_image_btn, image_area_btn = bisa_screen(win, bisa_image_index)
                    popup_close_btn = None
                continue

            if back_btn.contains(click):
                start_btn, quit_btn, bisa_btn = start_screen(win)
                screen = "start"
            elif next_image_btn.contains(click):
                bisa_image_index = (bisa_image_index + 1) % 2
                back_btn, scroll_up_btn, scroll_down_btn, statue_btn, next_image_btn, image_area_btn = bisa_screen(win, bisa_image_index)
            elif image_area_btn.contains(click) and bisa_image_index == 1:
                popup_close_btn = draw_bisa_mark_popup(win)
            elif scroll_up_btn.contains(click) and ACTIVE_SCROLL is not None:
                ACTIVE_SCROLL.scroll(-1)
            elif scroll_down_btn.contains(click) and ACTIVE_SCROLL is not None:
                ACTIVE_SCROLL.scroll(1)
            elif statue_btn.contains(click):
                popup_close_btn = draw_bisa_popup(win)

    win.close()


if __name__ == "__main__":
    try:
        main()
    except GraphicsError:
        pass
