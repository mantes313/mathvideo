"""Lentos stiliaus Math Shorts: hook'as, sprendimas kreida žingsnis po žingsnio su slinkimu, garsai."""
import os
from manim import *

LANG = os.environ.get("VLANG", "lt")
HERE = os.path.dirname(os.path.abspath(__file__))
A = lambda f: os.path.join(HERE, "assets", f)

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.frame_rate = 30

CHALK = "#F3F0E6"
CYEL = "#F6D860"
CBLU = "#9ED8F0"
CPNK = "#F4A3C0"
HAND = "Caveat"
BOTTOM = -3.9   # žemiau – TikTok/Shorts mygtukai
LEFT_X = -3.7


def T(lt, en):
    return lt if LANG == "lt" else en


def hand(s, size=80, color=CHALK, weight=BOLD):
    return Text(s, font=HAND, font_size=size, color=color, weight=weight, line_spacing=0.8)


def ctex(*s, size=104, color=CHALK):
    return MathTex(*s, font_size=size, color=color)


def chalk_box(m, buff=0.3, color=CYEL):
    """Ranka pieštas rėmelis: šiek tiek kreivas."""
    r = m.get_corner(UR) + np.array([buff, buff * 0.8, 0])
    l = m.get_corner(DL) - np.array([buff, buff * 0.8, 0])
    j = lambda: np.random.uniform(-0.06, 0.06, 3) * np.array([1, 1, 0])
    pts = [np.array([l[0], r[1], 0]) + j(), r + j(), np.array([r[0], l[1], 0]) + j(), l + j(),
           np.array([l[0], r[1], 0]) + np.array([0.15, 0.04, 0])]
    return VMobject(color=color, stroke_width=7).set_points_smoothly(pts) if False else \
        VMobject(color=color, stroke_width=7).set_points_as_corners(pts)


class Board(Scene):
    def setup(self):
        np.random.seed(3)
        bg = ImageMobject(A("board.png")).set(height=16)
        self.add(bg)
        self.content = VGroup()   # viskas, kas slenka kartu

    # --- garsai ---
    def chalk_snd(self, rt):
        d = min([0.6, 0.8, 1.0, 1.2, 1.5, 2.0], key=lambda x: abs(x - rt))
        self.add_sound(A(f"chalk_{d}.wav"))

    def write(self, *mobs, rt=1.0, **kw):
        self.chalk_snd(rt)
        self.play(*[Write(m) for m in mobs], run_time=rt, **kw)

    def scroll_if_needed(self, new_bottom):
        if new_bottom < BOTTOM:
            dy = BOTTOM - new_bottom + 0.3
            self.add_sound(A("whoosh.wav"))
            self.play(self.content.animate.shift(UP * dy), run_time=0.6, rate_func=smooth)
            return dy
        return 0

    def step(self, m, gap=0.75, x=LEFT_X, rt=1.0, note=None):
        """Užrašo naują eilutę po paskutine; jei netelpa, lenta nuslenka aukštyn."""
        last = self.content[-1] if len(self.content) else None
        y = (last.get_bottom()[1] - gap) if last is not None else 4.5
        m.next_to(np.array([x, y, 0]), DOWN, buff=0).align_to(np.array([x, 0, 0]), LEFT)
        dy = self.scroll_if_needed(m.get_bottom()[1])
        m.shift(UP * dy)
        if m.get_right()[0] > 4.0:
            m.scale_to_fit_width(4.0 - m.get_left()[0]).align_to(np.array([x, 0, 0]), LEFT)
        self.content.add(m)
        self.write(m, rt=rt)
        if note is not None:
            n = hand(note, 62, CYEL).next_to(m, RIGHT, buff=0.35)
            if n.get_right()[0] > 4.15:
                n.next_to(m, DOWN, buff=0.12).align_to(m, LEFT).shift(RIGHT * 0.3)
            arrow = hand("←", 50, CYEL).next_to(n, LEFT, buff=0.08) if n.get_left()[0] > m.get_right()[0] else None
            grp = VGroup(n) if arrow is None else VGroup(arrow, n)
            self.content.add(grp)
            self.write(grp, rt=0.6)
        return m


class B1(Board):
    def construct(self):
        # ---------- HOOK (0–4 s) ----------
        h1 = hand(T("Bijai egzamino?", "Scared of your maths exam?"), 120)
        fitw = lambda m: m.scale_to_fit_width(min(m.width, 8.0))
        fitw(h1).move_to(UP * 1.5)
        self.write(h1, rt=0.8)
        self.wait(0.5)
        h2 = fitw(hand(T("Nesijaudink.\nPažiūrim vieną iš sunkesnių", "Relax. Let's do\none of the harder ones"), 78, CYEL))
        h2.next_to(h1, DOWN, buff=0.6)
        self.write(h2, rt=1.0)
        self.wait(0.7)
        self.add_sound(A("whoosh.wav"))
        self.play(FadeOut(h1, shift=UP), FadeOut(h2, shift=UP), run_time=0.4)

        # ---------- SĄLYGA ----------
        title = hand(T("Rask abc", "Find abc"), 110, CYEL)
        title.move_to(UP * 5.2).align_to(np.array([LEFT_X, 0, 0]), LEFT)
        cond = hand("(a, b, c > 0)", 64, CBLU).next_to(title, RIGHT, buff=0.35).align_to(title, DOWN)
        if cond.get_right()[0] > 4.0:
            cond.next_to(title, DOWN, buff=0.1).align_to(title, LEFT)
        self.content.add(title, cond)
        self.write(title, cond, rt=0.8)
        e1 = ctex("a^2", "b^3", "c^4", "=", "5^{10}")
        e2 = ctex("a^2", "b", "=", "5^{6}")
        self.step(e1, gap=0.6, x=LEFT_X + 0.6, rt=1.0)
        e2.next_to(e1, DOWN, buff=0.4).align_to(e1, LEFT)
        e2.shift(RIGHT * (e1[3].get_center()[0] - e2[2].get_center()[0]))  # sulygiuojam ties „=“
        self.content.add(e2)
        self.write(e2, rt=0.8)

        # ---------- PAGALVOK (3 s) ----------
        th = hand(T("Pabandyk pats…", "Try it yourself…"), 64, CBLU).move_to(DOWN * 2.2)
        self.play(FadeIn(th), run_time=0.3)
        for k in (3, 2, 1):
            n = hand(str(k), 110, CYEL).next_to(th, DOWN, buff=0.3)
            self.add_sound(A("tick.wav"))
            self.add(n); self.wait(0.9); self.remove(n)
        self.play(FadeOut(th), run_time=0.3)

        # ---------- SPRENDIMAS ----------
        times = ctex(r"\times", color=CYEL).next_to(e2, LEFT, buff=0.35)
        note1 = hand(T("sudauginam!", "multiply them!"), 62, CYEL).next_to(VGroup(e1, e2), RIGHT, buff=0.3)
        if note1.get_right()[0] > 4.15:
            note1.next_to(e2, DOWN, buff=0.15).align_to(e2, RIGHT)
        self.content.add(times, note1)
        self.write(times, note1, rt=0.7)
        line = Line(LEFT * 0.1, RIGHT * 0.1, color=CHALK, stroke_width=6)
        line.put_start_and_end_on(np.array([times.get_left()[0], e2.get_bottom()[1] - 0.25, 0]),
                                  np.array([e1.get_right()[0] + 0.2, e2.get_bottom()[1] - 0.25, 0]))
        if note1.get_top()[1] < e2.get_bottom()[1]:
            line.shift(DOWN * (note1.height + 0.1))
        self.content.add(line)
        self.chalk_snd(0.6); self.play(Create(line), run_time=0.5)

        e3 = ctex("a^4", "b^4", "c^4", "=", "5^{16}")
        self.step(e3, gap=0.4, x=e1.get_left()[0], rt=1.0, note=T("laipsniai susideda", "exponents add up"))
        self.wait(0.6)
        e4 = ctex("(abc)^4", "=", "5^{16}")
        self.step(e4, gap=0.55, x=e1.get_left()[0], rt=1.0, note=T("tai juk abc ketvirtuoju!", "that's abc to the 4th!"))
        self.wait(0.6)
        e5 = ctex("abc", "=", "5^4", "=", "625", size=98)
        self.step(e5, gap=0.6, x=e1.get_left()[0], rt=1.2)
        box = chalk_box(e5[4], buff=0.18)
        self.content.add(box)
        self.chalk_snd(0.6)
        self.play(Create(box), e5[4].animate.set_color(CYEL), run_time=0.6)
        self.add_sound(A("ding.wav"))
        self.play(Indicate(VGroup(e5[4], box), color=CYEL, scale_factor=1.1), run_time=0.8)
        self.wait(0.6)

        # ---------- PABAIGA ----------
        end = hand(T("Išsprendei? Rašyk komentaruose", "Got it? Tell me in the comments"), 64, CBLU)
        end.scale_to_fit_width(min(end.width, 8.0))
        dy = self.scroll_if_needed(e5.get_bottom()[1] - 1.4)
        end.next_to(e5, DOWN, buff=0.9).set_x(0)
        self.add_sound(A("pop.wav"))
        self.play(FadeIn(end, shift=UP * 0.3), run_time=0.5)
        self.wait(2.0)
