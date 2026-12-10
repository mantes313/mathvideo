"""Nauji EN formatai: X1 IQ testas (neon), X2 istorija (žmogeliukai, dangus), X3 ginčas (split), X4 pabėgimas (kambarys), X5 triukas (juodas).
Be rankos/lentos. Laikas – pagal balso segmentus (timings4_*), kaip wb.py."""
import json, os
from manim import *

LANG = os.environ.get("VLANG", "en")
HERE = os.path.dirname(os.path.abspath(__file__))
A = lambda f: os.path.join(HERE, "assets", f)
GAP = float(os.environ.get("WB_GAP", "0.25"))
END_HOLD = float(os.environ.get("WB_END", "1.6"))
config.pixel_width, config.pixel_height = 1080, 1920
config.frame_width, config.frame_height = 9, 16
config.frame_rate = 30
import scripts7

SANS = "Fira Sans"
HEAD = "Permanent Marker"
CYAN, PINK, YEL, LIME, WHITE_ = "#3EF2FF", "#FF4FD8", "#FFE45C", "#7CFF6B", "#FFFFFF"
INK = "#1B2A4A"


def txt(s, size=60, color=WHITE_, font=SANS, weight=BOLD):
    return Text(s, font=font, font_size=size, color=color, weight=weight)


def fitw(m, w=8.2):
    return m.scale_to_fit_width(min(m.width, w))


def mt(*s, size=110, color=WHITE_):
    return MathTex(*s, font_size=size, color=color)


class Person(VGroup):
    """Žmogeliukas: galva, kūnas, rankos, kojos. set_phase() – ėjimui."""
    def __init__(self, color=INK, h=2.6, fill=WHITE_, **kw):
        super().__init__(**kw)
        self.h, self.col = h, color
        u = h / 2.6
        self.head = Circle(radius=0.34 * u, color=color, stroke_width=8).set_fill(fill, 1)
        self.head.move_to(UP * (h - 0.34 * u))
        self.neck = self.head.get_bottom()
        self.hip = UP * (0.95 * u)
        self.body = Line(self.neck, self.hip, color=color, stroke_width=9)
        self.arms = VGroup(Line(self.neck + DOWN * 0.25 * u, self.neck + DOWN * 0.95 * u + LEFT * 0.45 * u),
                           Line(self.neck + DOWN * 0.25 * u, self.neck + DOWN * 0.95 * u + RIGHT * 0.45 * u)).set_stroke(color, 8)
        self.legs = VGroup(Line(self.hip, LEFT * 0.35 * u), Line(self.hip, RIGHT * 0.35 * u)).set_stroke(color, 8)
        eyes = VGroup(Dot(radius=0.035 * u, color=color).move_to(self.head.get_center() + LEFT * 0.11 * u + UP * 0.05 * u),
                      Dot(radius=0.035 * u, color=color).move_to(self.head.get_center() + RIGHT * 0.11 * u + UP * 0.05 * u))
        smile = Arc(radius=0.14 * u, start_angle=-2.4, angle=1.66, color=color, stroke_width=5).move_to(self.head.get_center() + DOWN * 0.1 * u)
        self.face = VGroup(eyes, smile)
        self.add(self.legs, self.body, self.arms, self.head, self.face)
        self.phase = 0.0

    def set_phase(self, ph):
        u = self.h / 2.6
        hip = self.body.get_end()
        a = np.sin(ph) * 0.38
        foot = lambda s: hip + DOWN * 0.95 * u * np.cos(s * a) + RIGHT * 0.95 * u * np.sin(s * a)
        self.legs[0].put_start_and_end_on(hip, foot(1))
        self.legs[1].put_start_and_end_on(hip, foot(-1))
        return self

    def wave(self):
        sh = self.arms[1].get_start()
        return self.arms[1].animate.put_start_and_end_on(sh, sh + UP * 0.7 * self.h / 2.6 + RIGHT * 0.45 * self.h / 2.6)


def bubble(s, w=5.2, size=44, color=INK, fill=WHITE_, tail=DOWN + LEFT):
    t = Text(s, font=SANS, font_size=size, color=color, weight=BOLD, line_spacing=0.9)
    if t.width > w:
        t.scale_to_fit_width(w)
    box = RoundedRectangle(width=t.width + 0.6, height=t.height + 0.5, corner_radius=0.3,
                           fill_color=fill, fill_opacity=1, stroke_color=color, stroke_width=5)
    t.move_to(box)
    tip = box.get_corner(tail) + (tail * np.array([-0.6, 0, 0])) + UP * 0.0
    tri = Polygon(tip + RIGHT * 0.15 * (-tail[0] if tail[0] else 1), tip + RIGHT * 0.65 * (-tail[0] if tail[0] else 1),
                  tip + tail * 0.55 + RIGHT * 0.2 * (-tail[0] if tail[0] else 1),
                  fill_color=fill, fill_opacity=1, stroke_color=color, stroke_width=5)
    return VGroup(tri, box, t)


class Stage(Scene):
    VID = ""
    BG = "bg_neon.png"

    def setup(self):
        self.add(ImageMobject(A(self.BG)).set(height=16))
        self.segs = {s["key"]: s for s in scripts7.VIDEOS[self.VID]}
        p = os.path.join(HERE, f"timings4_{self.VID}_{LANG}.json")
        self.real = json.load(open(p)) if os.path.exists(p) else None
        self.marks, self._cur = {}, None

    def seg(self, key):
        if self._cur:
            el = self.renderer.time - self._t0
            need = (self.real[self._cur] if self.real else len(self.segs[self._cur]["en"]) / 14.5) + GAP
            if need - el > 0.04:
                self.wait(need - el)
        self._cur = key
        if key:
            self._t0 = self.renderer.time
            self.marks[key] = round(self.renderer.time, 3)

    def finish(self):
        self.seg(None)
        self.wait(0.2)
        json.dump(self.marks, open(os.path.join(HERE, f"marks4_{self.VID}_{LANG}.json"), "w"), indent=1)
        self.wait(END_HOLD)

    def timer(self, pos, secs=3, color=CYAN, r=0.75):
        ring = Circle(radius=r, color=color, stroke_width=10).move_to(pos)
        bg = Circle(radius=r, color="#FFFFFF", stroke_width=10, stroke_opacity=0.2).move_to(pos)
        self.play(FadeIn(bg), Create(ring), run_time=0.2)
        for k in range(secs, 0, -1):
            n = txt(str(k), 80, color).move_to(pos)
            self.add_sound(A("wb_tick.wav"))
            self.add(n)
            self.play(Uncreate(ring.copy()), run_time=0.95, rate_func=linear) if False else self.wait(0.95)
            self.remove(n)
        self.play(FadeOut(bg), FadeOut(ring), run_time=0.15)

    def pop(self, m, rt=0.3):
        self.add_sound(A("wb_pop.wav"))
        self.play(FadeIn(m, scale=1.3), run_time=rt)


# ---------------- X1: IQ testas (neon) ----------------
class X1(Stage):
    VID, BG = "x1", "bg_neon.png"

    def level_bar(self, k):
        dots = VGroup(*[RoundedRectangle(width=1.7, height=0.32, corner_radius=0.16,
                                         fill_color=(LIME if i < k else "#FFFFFF"), fill_opacity=(1 if i < k else 0.15),
                                         stroke_width=0) for i in range(3)]).arrange(RIGHT, buff=0.25).move_to(UP * 6.9)
        return dots

    def construct(self):
        self.seg("hook")
        h1 = txt("IQ TEST", 150, CYAN, font=HEAD).move_to(UP * 4.6)
        h2 = fitw(txt("Only 1% pass level 3", 64, PINK)).next_to(h1, DOWN, buff=0.4)
        bar = self.level_bar(0)
        self.add_sound(A("wb_whoosh.wav"))
        self.play(FadeIn(h1, scale=1.6), FadeIn(bar), run_time=0.5)
        self.play(Write(h2), run_time=0.6)
        self.play(VGroup(h1, h2).animate.scale(0.55).move_to(UP * 5.7), run_time=0.4)
        rounds = [
            ("q1", "a1", "LEVEL 1", lambda: mt(r"2,\ 6,\ 12,\ 20,\ ?", size=120),
             lambda: VGroup(mt(r"+4\ \ +6\ \ +8\ \ +10", size=80, color=YEL), mt(r"?=30", size=130, color=LIME)).arrange(DOWN, buff=0.4)),
            ("q2", "a2", "LEVEL 2", lambda: VGroup(txt("3 cats  →  3 mice  →  3 min", 52), txt("? cats  →  100 mice  →  100 min", 52)).arrange(DOWN, buff=0.5),
             lambda: VGroup(txt("1 cat = 1 mouse / 3 min", 54, YEL), txt("3 cats", 120, LIME)).arrange(DOWN, buff=0.4)),
            ("q3", "a3", "LEVEL 3", lambda: VGroup(txt("bat + ball = $1.10", 64), txt("bat = ball + $1.00", 64), txt("ball = ?", 80, PINK)).arrange(DOWN, buff=0.45),
             lambda: VGroup(txt("ball $0.05   bat $1.05", 58, YEL), txt("5 cents", 130, LIME)).arrange(DOWN, buff=0.4)),
        ]
        prev = VGroup()
        for i, (qk, ak, lv, qf, af) in enumerate(rounds):
            self.seg(qk)
            if len(prev):
                self.play(FadeOut(prev, shift=LEFT * 3), run_time=0.3)
            badge = txt(lv, 70, YEL, font=HEAD).move_to(UP * 3.9)
            q = fitw(qf()).scale(1.12).move_to(UP * 1.2); fitw(q, 8.4)
            self.add_sound(A("wb_whoosh.wav"))
            self.play(FadeIn(badge, shift=DOWN * 0.5), FadeIn(q, shift=UP * 0.5), run_time=0.45)
            self.seg(None) if False else None
            # laikmatis po klausimo
            el = self.renderer.time - self._t0
            need = self.real[qk] + 0.2 if self.real else len(self.segs[qk]["en"]) / 14.5
            if need - el > 0:
                self.wait(need - el)
            self.timer(DOWN * 1.9, r=0.95)
            self.seg(ak)
            a = fitw(af()).move_to(DOWN * 3.3)
            self.add_sound(A("wb_ding.wav"))
            self.play(FadeIn(a, scale=1.4), run_time=0.4)
            nb = self.level_bar(i + 1)
            self.play(Transform(bar, nb), run_time=0.3)
            prev = VGroup(badge, q, a)
        self.seg("outro")
        self.play(FadeOut(prev), run_time=0.3)
        sc = txt("Your score?", 110, CYAN, font=HEAD).move_to(UP * 1.5)
        opts = VGroup(*[txt(s, 90, c) for s, c in (("1/3", "#FFFFFF"), ("2/3", YEL), ("3/3", LIME))]).arrange(RIGHT, buff=0.9).move_to(DOWN * 0.6)
        self.pop(sc)
        self.play(LaggedStart(*[FadeIn(o, scale=1.4) for o in opts], lag_ratio=0.25), run_time=0.8)
        cm = txt("Comment below ↓", 64, PINK).move_to(DOWN * 2.6)
        self.play(FadeIn(cm), run_time=0.3)
        self.finish()


# ---------------- X2: istorija (dingęs doleris) ----------------
class X2(Stage):
    VID, BG = "x2", "bg_sky.png"

    def money(self, v, color="#2E9E4F"):
        r = RoundedRectangle(width=1.1, height=0.55, corner_radius=0.08, fill_color=color, fill_opacity=1, stroke_color="#1B5E30", stroke_width=4)
        return VGroup(r, txt(f"${v}", 34, WHITE_).move_to(r))

    def construct(self):
        G = DOWN * 4.15
        cols = ["#E63946", "#1F6FEB", "#F4A300"]
        fr = VGroup(*[Person(c, 2.4) for c in cols]).arrange(RIGHT, buff=0.55).move_to(G + LEFT * 6 + UP * 1.2)
        hotel = VGroup(Rectangle(width=3.6, height=5.2, fill_color="#F2E8CF", fill_opacity=1, stroke_color=INK, stroke_width=6),
                       txt("HOTEL", 56, "#C1121F", font=HEAD)).move_to(RIGHT * 2.5 + DOWN * 1.6)
        hotel[1].move_to(hotel[0].get_top() + DOWN * 0.5)
        door = Rectangle(width=1.1, height=1.8, fill_color="#8D5524", fill_opacity=1, stroke_color=INK, stroke_width=5).move_to(hotel[0].get_bottom() + UP * 0.9)
        clerk = Person("#2A9D8F", 2.2).move_to(RIGHT * 3.0 + DOWN * 2.25)
        title = fitw(txt("The missing dollar", 72, INK, font=HEAD), 8.0).move_to(UP * 6.6)
        self.seg("s1")
        self.add(hotel, door)
        self.play(FadeIn(title, shift=DOWN * 0.4), run_time=0.4)
        for f in fr:
            f.add_updater(lambda m: m.set_phase(m.get_center()[0] * 4))
        self.play(fr.animate.move_to(G + LEFT * 1.6 + UP * 1.2), run_time=1.6, rate_func=linear)
        for f in fr:
            f.clear_updaters(); f.set_phase(0)
        cash = VGroup(*[self.money(10).next_to(f, UP, buff=0.25) for f in fr])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cash], lag_ratio=0.2), run_time=0.6)
        total = txt("$30", 96, INK).move_to(UP * 3.9)
        self.play(*[c.animate.move_to(total.get_center()) for c in cash], run_time=0.7)
        self.remove(*cash); self.add_sound(A("wb_ding.wav")); self.play(FadeIn(total, scale=1.4), run_time=0.3)

        self.seg("s2")
        self.play(FadeIn(clerk, shift=UP * 0.3), run_time=0.3)
        b = bubble("Oops, it's only $25!", 4.6, 42, tail=DOWN + RIGHT).next_to(clerk, UP, buff=0.2).shift(LEFT * 1.0)
        self.pop(b)
        t25 = txt("$25", 96, INK).move_to(total)
        self.play(Transform(total, t25), run_time=0.4)
        five = self.money(5, "#3A86FF").next_to(clerk, LEFT, buff=0.1)
        self.play(FadeIn(five), FadeOut(b), run_time=0.4)

        self.seg("s3")
        boy = Person("#6D597A", 1.9).move_to(RIGHT * 0.9 + DOWN * 2.45)
        self.play(FadeIn(boy, shift=LEFT * 0.4), five.animate.next_to(boy, UP, buff=0.15), run_time=0.5)
        b2 = bubble("5 won't split by 3…", 4.2, 40, tail=DOWN + RIGHT).next_to(boy, UP, buff=0.9).shift(LEFT * 0.5)
        self.pop(b2)
        ones = VGroup(*[self.money(1).scale(0.8).next_to(f, UP, buff=0.25) for f in fr])
        two = self.money(2, "#FF006E").next_to(boy, UP, buff=0.15)
        self.play(FadeOut(five), FadeIn(two), LaggedStart(*[FadeIn(o, shift=DOWN * 0.3) for o in ones], lag_ratio=0.2), FadeOut(b2), run_time=0.9)

        self.seg("s4")
        eq = VGroup(mt(r"3 \times \$9 = \$27", size=90, color=INK), mt(r"\$27 + \$2 = \$29", size=90, color=INK)).arrange(DOWN, buff=0.35).move_to(UP * 4.3)
        self.play(FadeOut(total), FadeIn(eq[0]), run_time=0.4)
        self.wait(1.6)
        self.play(FadeIn(eq[1]), run_time=0.4)
        q = txt("$30 − $29 = ?", 84, "#C1121F", font=HEAD).move_to(UP * 2.3)
        self.wait(1.2)
        self.add_sound(A("wb_whoosh.wav"))
        self.play(FadeIn(q, scale=1.5), *[Wiggle(f) for f in fr], run_time=0.8)

        self.seg("s5")
        self.play(FadeOut(q), run_time=0.2)
        x = Cross(eq[1], stroke_color="#C1121F", stroke_width=10)
        self.play(Create(x), run_time=0.4)
        n1 = fitw(txt("$27 already includes the $2", 54, "#C1121F"), 8.2).move_to(UP * 2.3)
        self.play(FadeIn(n1), run_time=0.4)

        self.seg("s6")
        good = VGroup(mt(r"\$25 + \$2 = \$27", size=88, color="#1E8E55"), mt(r"\$27 + \$3 = \$30", size=88, color="#1E8E55")).arrange(DOWN, buff=0.35).move_to(UP * 4.3)
        self.play(FadeOut(eq), FadeOut(x), FadeOut(n1), FadeIn(good[0]), run_time=0.5)
        self.wait(2.4)
        self.add_sound(A("wb_ding.wav"))
        self.play(FadeIn(good[1], scale=1.3), *[f.wave() for f in fr], run_time=0.6)

        self.seg("outro")
        o = fitw(txt("Did it fool you? ↓", 70, INK, font=HEAD), 8.0).move_to(UP * 2.3)
        self.play(FadeIn(o, shift=UP * 0.3), run_time=0.4)
        self.finish()


# ---------------- X3: ginčas 8÷2(2+2) ----------------
class X3(Stage):
    VID, BG = "x3", "bg_split.png"

    def construct(self):
        eq = mt(r"8 \div 2(2+2) = ?", size=120, color=INK)
        card = VGroup(RoundedRectangle(width=eq.width + 0.8, height=eq.height + 0.7, corner_radius=0.25, fill_color=WHITE_, fill_opacity=1, stroke_color=INK, stroke_width=6), eq)
        eq.move_to(card[0]); fitw(card, 8.4); card.move_to(UP * 5.6)
        mx = Person("#9A3412", 3.0).move_to(LEFT * 2.4 + DOWN * 3.4)
        mi = Person("#0F766E", 3.0).move_to(RIGHT * 2.4 + DOWN * 3.4)
        nmx = txt("MAX", 56, INK, font=HEAD).next_to(mx, DOWN, buff=0.25)
        nmi = txt("MIA", 56, INK, font=HEAD).next_to(mi, DOWN, buff=0.25)
        vs = txt("VS", 110, WHITE_, font=HEAD).move_to(DOWN * 2.6)
        self.seg("s1")
        self.add_sound(A("wb_whoosh.wav"))
        self.play(FadeIn(card, scale=1.4), run_time=0.5)
        self.play(FadeIn(mx, shift=RIGHT), FadeIn(mi, shift=LEFT), FadeIn(nmx), FadeIn(nmi), run_time=0.6)
        self.pop(vs)
        self.seg("max")
        b1 = bubble("It's 1!", 3.2, 80, tail=DOWN + LEFT).next_to(mx, UP, buff=0.35)
        self.pop(b1)
        w1 = fitw(mt(r"8 \div (2\cdot 4)", r"= 1", size=70, color=INK), 3.9).move_to(LEFT * 2.25 + UP * 1.6)
        self.play(FadeIn(w1), Wiggle(mx), run_time=0.6)
        self.seg("mia")
        b2 = bubble("No, 16!", 3.2, 80, tail=DOWN + RIGHT).next_to(mi, UP, buff=0.35)
        self.pop(b2)
        w2 = fitw(mt(r"(8\div 2)\cdot 4", r"= 16", size=70, color=INK), 3.9).move_to(RIGHT * 2.25 + UP * 1.6)
        self.play(FadeIn(w2), Wiggle(mi), run_time=0.6)
        self.seg("pick")
        pk = txt("Pick a side!", 80, WHITE_, font=HEAD).move_to(UP * 3.9)
        self.pop(pk)
        self.timer(UP * 2.3, secs=3, color=WHITE_)
        self.seg("s2")
        self.play(FadeOut(VGroup(b1, b2, w1, w2, pk, vs)), run_time=0.3)
        steps = VGroup(mt(r"8 \div 2(4)", size=100, color=INK), mt(r"= 4 \cdot 4", size=100, color=INK), mt(r"= 16", size=130, color="#065F46")).arrange(DOWN, buff=0.35).move_to(UP * 2.3)
        rule = txt("÷ and × : left to right", 52, INK).move_to(UP * 0.0)
        self.play(FadeIn(steps[0]), run_time=0.4)
        self.wait(2.5)
        self.play(FadeIn(rule), run_time=0.3)
        self.wait(1.8)
        self.play(FadeIn(steps[1]), run_time=0.4)
        self.wait(1.8)
        self.add_sound(A("wb_ding.wav"))
        self.play(FadeIn(steps[2], scale=1.4), mi.wave(), run_time=0.5)
        self.seg("s3")
        tip = fitw(txt("Write it clearly: (8÷2)·4", 50, INK), 8.2).move_to(DOWN * 0.1)
        self.play(FadeOut(rule), FadeIn(tip), Wiggle(mx), run_time=0.6)
        self.seg("outro")
        o = VGroup(txt("Team 1", 70, "#9A3412", font=HEAD), txt("or", 50, INK), txt("Team 16", 70, "#0F766E", font=HEAD)).arrange(RIGHT, buff=0.35).move_to(DOWN * 1.2); fitw(o, 8.2)
        self.pop(o)
        self.finish()


# ---------------- X4: pabėk iš kambario ----------------
class X4(Stage):
    VID, BG = "x4", "bg_room.png"

    def construct(self):
        door = VGroup(Rectangle(width=3.4, height=6.0, fill_color="#5C3D2E", fill_opacity=1, stroke_color="#2B1B14", stroke_width=10),
                      Circle(radius=0.15, fill_color=YEL, fill_opacity=1, stroke_width=0)).move_to(DOWN * 2.6 + RIGHT * 1.9)
        door[1].move_to(door[0].get_right() + LEFT * 0.45)
        pad = VGroup(*[RoundedRectangle(width=1.0, height=1.25, corner_radius=0.12, fill_color="#111", fill_opacity=1, stroke_color=CYAN, stroke_width=5) for _ in range(3)]).arrange(RIGHT, buff=0.18).move_to(UP * 5.5)
        qs = VGroup(*[txt("?", 80, CYAN).move_to(p) for p in pad])
        guy = Person("#F1FAEE", 2.6, fill="#E9C46A").move_to(LEFT * 2.2 + DOWN * 4.2)
        lock = txt("LOCKED", 52, "#FF3B30", font=HEAD).move_to(door[0].get_top() + DOWN * 0.6)
        self.seg("s1")
        self.add(door, lock)
        self.play(FadeIn(guy, shift=UP * 0.4), run_time=0.3)
        self.add_sound(A("wb_whoosh.wav"))
        self.play(FadeIn(pad, shift=DOWN * 0.4), FadeIn(qs), run_time=0.5)
        self.play(Wiggle(guy), run_time=0.6)
        clues = [("c1", "1. digits add up to 10"), ("c2", "2. first = 2 × last"), ("c3", "3. middle is biggest, all different")]
        notes = VGroup()
        for i, (k, s) in enumerate(clues):
            self.seg(k)
            t = Text(s, font=SANS, font_size=40, color=INK, weight=BOLD)
            fitw(t, 6.8)
            n = VGroup(RoundedRectangle(width=7.4, height=0.95, corner_radius=0.08, fill_color="#FFE45C", fill_opacity=1, stroke_width=0), t)
            t.move_to(n[0])
            n.rotate((-1.5 + 1.5 * i) * DEGREES).move_to(UP * (3.85 - 1.15 * i))
            self.add_sound(A("wb_pop.wav"))
            self.play(FadeIn(n, shift=LEFT * 4), run_time=0.4)
            notes.add(n)
        self.seg("go")
        self.timer(LEFT * 2.2 + UP * 0.1, secs=5, color="#FF3B30")
        self.seg("s2")
        tries = VGroup(*[txt(s, 50, c) for s, c in (("last 1 → 2 7 1  ✓", LIME), ("last 2 → 4 4 2  ✗", "#FF6B6B"), ("last 3 → 6 1 3  ✗", "#FF6B6B"))]).arrange(DOWN, buff=0.3, aligned_edge=LEFT); fitw(tries, 4.2); tries.move_to(LEFT * 2.25 + DOWN * 0.6)
        self.play(FadeIn(tries[0], shift=RIGHT * 0.3), run_time=0.4)
        self.seg("s3")
        self.play(FadeIn(tries[1], shift=RIGHT * 0.3), run_time=0.4)
        self.wait(2.2)
        self.play(FadeIn(tries[2], shift=RIGHT * 0.3), run_time=0.4)
        self.seg("outro")
        code = VGroup(*[txt(d, 80, LIME).move_to(p) for d, p in zip("271", pad)])
        self.add_sound(A("wb_ding.wav"))
        self.play(*[Transform(q, c) for q, c in zip(qs, code)], pad.animate.set_stroke(LIME), run_time=0.5)
        op = txt("OPEN", 52, LIME, font=HEAD).move_to(lock)
        self.play(Transform(lock, op), door[0].animate.stretch(0.15, 0, about_edge=LEFT).set_fill("#2B1B14"), FadeOut(door[1]), run_time=0.7)
        guy.add_updater(lambda m: m.set_phase(m.get_center()[0] * 4))
        self.play(guy.animate.move_to(door[0].get_center() + RIGHT * 0.6 + DOWN * 1.6), run_time=1.2, rate_func=linear)
        guy.clear_updaters()
        self.play(FadeOut(guy), run_time=0.3)
        self.finish()


# ---------------- X5: triukas ×11 ----------------
class X5(Stage):
    VID, BG = "x5", "bg_black.png"

    def show(self, a, b, mid, res, y=0.4):
        top = mt(f"{a}{b}", r"\times 11", size=150).move_to(UP * (y + 2.0))
        self.play(FadeIn(top, scale=1.3), run_time=0.35)
        slots = VGroup(mt(str(a), size=170, color=YEL), mt(r"\square", size=170, color=CYAN), mt(str(b), size=170, color=YEL)).arrange(RIGHT, buff=0.35).move_to(UP * y)
        self.play(FadeIn(slots[0]), FadeIn(slots[2]), FadeIn(slots[1]), run_time=0.4)
        s = mt(f"{a}+{b}={a+b}", size=90, color=CYAN).move_to(DOWN * (0.6 - y + 1.2))
        self.play(FadeIn(s, shift=UP * 0.3), run_time=0.35)
        return top, slots, s

    def construct(self):
        self.seg("s1")
        h = VGroup(txt("× 11", 200, YEL, font=HEAD), txt("in 1 second", 80, WHITE_)).arrange(DOWN, buff=0.3).move_to(UP * 3.0)
        self.add_sound(A("wb_whoosh.wav"))
        self.play(FadeIn(h, scale=1.6), run_time=0.5)
        self.seg("s2")
        self.play(h.animate.scale(0.5).move_to(UP * 6.6), run_time=0.35)
        top, slots, s = self.show(5, 3, 8, 583)
        self.wait(1.4)
        r = mt("583", size=210, color=LIME).move_to(slots)
        self.add_sound(A("wb_ding.wav"))
        self.play(Transform(slots, r), run_time=0.45)
        self.seg("s3")
        self.play(FadeOut(VGroup(top, slots, s)), run_time=0.25)
        top, slots, s = self.show(7, 8, 15, 858)
        self.wait(2.0)
        carry = mt(r"7+1=8", size=80, color=PINK).next_to(s, DOWN, buff=0.4)
        self.play(FadeIn(carry), Transform(slots[1], mt("5", size=170, color=CYAN).move_to(slots[1])), run_time=0.4)
        self.wait(1.0)
        r = mt("858", size=210, color=LIME).move_to(slots)
        self.add_sound(A("wb_ding.wav"))
        self.play(Transform(slots, r), run_time=0.45)
        self.seg("s4")
        self.play(FadeOut(VGroup(top, slots, s, carry)), run_time=0.25)
        q = mt(r"64 \times 11 = ?", size=150).move_to(UP * 1.8)
        self.play(FadeIn(q, scale=1.3), run_time=0.35)
        el = self.renderer.time - self._t0
        if self.real and self.real["s4"] + 0.2 - el > 0:
            self.wait(self.real["s4"] + 0.2 - el)
        self.timer(DOWN * 0.9, secs=3, color=YEL)
        self.seg("s5")
        a = mt("704", size=220, color=LIME).move_to(DOWN * 0.9)
        self.add_sound(A("wb_ding.wav"))
        self.play(FadeIn(a, scale=1.4), run_time=0.4)
        c = mt(r"6+4=10 \Rightarrow 7\,0\,4", size=70, color=PINK).next_to(a, DOWN, buff=0.5)
        self.play(FadeIn(c), run_time=0.3)
        self.seg("outro")
        o = fitw(txt("Comment a number ↓", 70, YEL, font=HEAD), 8.0).move_to(DOWN * 4.6)
        self.play(FadeIn(o, shift=UP * 0.3), run_time=0.35)
        self.finish()
