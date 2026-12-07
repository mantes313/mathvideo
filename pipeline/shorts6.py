"""Nauji formatai (kas dieną kitas stilius):
- Quiz: „Testas A/B/C/D“ tamsiame fone su laikmačiu (N16–N18)
- Graph: „Grafikas parodo atsakymą“ kreminiame popieriuje (N19–N21)
Paleidimas: ./r6.sh N16 lt"""
from wb import *
from scripts6 import VIDEOS

WT = "#F4F1E8"      # balta kreida / tekstas tamsiame fone
YEL = "#FFD447"
OK = "#3DDC84"
BAD = "#FF5A5F"
CARD = "#22365A"
SOFT = "#9FB3D9"
TEAL = "#2A6F97"


def wtex(*s, size=92, color=WT):
    return MathTex(*s, font_size=size, color=color)


def itex(*s, size=92, color=INK):
    return MathTex(*s, font_size=size, color=color)


def fit(m, w=8.0, h=None):
    if m.width > w:
        m.scale_to_fit_width(w)
    if h and m.height > h:
        m.scale_to_fit_height(h)
    return m


# =================== TESTAS A/B/C/D ===================
class Quiz(WhiteBoard):
    SCRIPTS = VIDEOS
    BG = "quiz_bg.png"
    POS = [LEFT * 2.05 + UP * 1.75, RIGHT * 2.05 + UP * 1.75, LEFT * 2.05 + DOWN * 0.05, RIGHT * 2.05 + DOWN * 0.05]

    def opt_card(self, letter, content):
        box = RoundedRectangle(width=3.95, height=1.55, corner_radius=0.22, fill_color=CARD, fill_opacity=1,
                               stroke_color="#4C6A9E", stroke_width=4)
        badge = Circle(radius=0.32, fill_color=YEL, fill_opacity=1, stroke_width=0)
        lt = Text(letter, font=SANS, weight=BOLD, font_size=34, color="#14203A").move_to(badge)
        b = VGroup(badge, lt).move_to(box.get_left() + RIGHT * 0.55)
        fit(content, 2.6, 1.15).move_to(box.get_center() + RIGHT * 0.38)
        return VGroup(box, b, content)

    def timer(self, y):
        self.seg("try")
        self.hand_away(0.3)
        lab = fit(hand(T("Rinkis per 3 sekundes", "Pick in 3 seconds"), 62, SOFT)).move_to(UP * (y + 1.25))
        c0 = UP * y
        ring = Circle(radius=0.72, stroke_color="#3A4F78", stroke_width=12).move_to(c0)
        t = ValueTracker(0)
        arc = always_redraw(lambda: Arc(radius=0.72, start_angle=PI / 2, angle=-TAU * max(1 - t.get_value(), 0.001),
                                        arc_center=c0, color=YEL, stroke_width=12))
        num = always_redraw(lambda: Text(str(max(1, 3 - int(t.get_value() * 3 - 1e-6))), font=SANS, weight=BOLD,
                                         font_size=72, color=WT).move_to(c0))
        self.play(FadeIn(lab), FadeIn(ring), run_time=0.3)
        self.add(arc, num)
        tick = float(os.environ.get("WB_TICK", "1.0"))
        for k in range(3):
            self.add_sound(A("wb_tick.wav"), time_offset=k * tick)
        self.play(t.animate.set_value(1), run_time=3 * tick, rate_func=linear)
        self.remove(arc, num)
        self.play(FadeOut(VGroup(lab, ring)), run_time=0.25)

    def run(self, task, options, correct, trap, solution, card, answer, task_y=4.15):
        tag = title(T("TESTAS", "QUIZ"), 92, YEL).move_to(UP * 6.6)
        sub = fit(hand(T("VBE A lygis · per 10 sekundžių", "10-second maths quiz"), 54, SOFT)).next_to(tag, DOWN, buff=0.15)

        self.seg("hook")
        self.write(tag, rt=0.7)
        self.write(sub, rt=0.6)

        self.seg("problem")
        fit(task, 8.2, 1.9).move_to(UP * task_y)
        self.write(task, rt=1.1)
        self.hand_away(0.3)

        self.seg("options")
        cards = [self.opt_card(L, o).move_to(p) for L, o, p in zip("ABCD", options, self.POS)]
        for c in cards:
            self.add_sound(A("wb_pop.wav"))
            self.play(FadeIn(c, shift=UP * 0.3, scale=0.9), run_time=0.3)

        self.timer(y=-2.45)

        self.seg("reveal")
        tr, ok = cards[trap], cards[correct]
        self.play(tr[0].animate.set_stroke(BAD, 8), run_time=0.3)
        self.play(Wiggle(tr, scale_value=1.05), run_time=0.6)
        others = [c for i, c in enumerate(cards) if i != correct]
        self.add_sound(A("wb_ding.wav"))
        self.play(ok[0].animate.set_fill(OK, 1).set_stroke(OK, 6), *[c.animate.set_opacity(0.35) for c in others], run_time=0.5)
        self.play(Indicate(ok, color=None, scale_factor=1.12), run_time=0.6)

        self.seg("solve")
        self.play(*[FadeOut(c) for c in others], ok.animate.scale(0.72).move_to(UP * 2.35), run_time=0.5)
        ys = [0.85, -0.6, -2.05, -3.5][:len(solution)]
        for m, y in zip(solution, ys):
            fit(m, 8.0, 1.3).move_to(UP * y)
            self.write(m, rt=0.9)
        self.hand_away(0.3)

        self.seg("rule")
        head, lines, slt, sen, scol = card
        c = self.rule_card(head, lines, slt, sen, stamp_color=scol, y=-0.6)
        self.card_out(c)

        self.seg("finish")
        fit(answer, 7.0, 1.35).move_to(DOWN * 4.95)
        self.write(answer, rt=0.7)
        self.boxed(answer, color=YEL)

        self.outro(y=-6.5, lt="Kurį pasirinkai? Rašyk ↓", en="Which did you pick? Comment ↓")


class N16(Quiz):
    VID = "n16"

    def construct(self):
        self.run(task=wtex(r"2^{x+1}+2^{x}=24", size=110),
                 options=[wtex("2"), wtex("3"), wtex("4"), wtex("8")], correct=1, trap=3,
                 solution=[wtex(r"2^{x+1}=2\cdot 2^{x}"), wtex(r"2^{x}\,(2+1)=24"), wtex(r"2^{x}=8=2^{3}", color=YEL)],
                 card=(T("LAIPSNIAI", "POWERS"), [MathTex(r"a^{m+n}=a^{m}\cdot a^{n}", font_size=96, color=DARK)],
                       "FORMULYNE NĖRA!", "REMEMBER THIS!", RED),
                 answer=wtex(r"x=3", size=120, color=YEL))


class N17(Quiz):
    VID = "n17"

    def construct(self):
        task = VGroup(fit(hand(T("Aritmetinė progresija", "Arithmetic sequence"), 70, WT)),
                      wtex(r"a_1=3,\quad d=4,\quad S_{10}=\,?", size=96)).arrange(DOWN, buff=0.3)
        self.run(task=task,
                 options=[wtex("420"), wtex("195"), wtex("210"), wtex("39")], correct=2, trap=0,
                 solution=[wtex(r"a_{10}=3+9\cdot 4=39"), wtex(r"S_{10}=\frac{(3+39)\cdot 10}{2}"), wtex(r"=42\cdot 5=210", color=YEL)],
                 card=(T("PROGRESIJOS SUMA", "SUM OF A SEQUENCE"), [MathTex(r"S_n=\frac{(a_1+a_n)\,n}{2}", font_size=100, color=DARK)],
                       "FORMULYNE YRA ✓", "REMEMBER THIS!", GREEN),
                 answer=wtex(r"S_{10}=210", size=120, color=YEL), task_y=4.05)


class N18(Quiz):
    VID = "n18"

    def construct(self):
        task = VGroup(fit(hand(T("5 berniukai ir 4 mergaitės, renkami 3", "5 boys and 4 girls, pick 3"), 66, WT)),
                      VGroup(wtex(r"P(", size=92), fit(hand(T("lygiai 2 mergaitės", "exactly 2 girls"), 62, WT)),
                             wtex(r")=\,?", size=92)).arrange(RIGHT, buff=0.12)).arrange(DOWN, buff=0.3)
        self.run(task=task,
                 options=[wtex(r"\frac{5}{42}"), wtex(r"\frac{10}{21}"), wtex(r"\frac{1}{3}"), wtex(r"\frac{5}{14}")], correct=3, trap=0,
                 solution=[wtex(r"C_9^3=84"), wtex(r"C_4^2\cdot C_5^1=6\cdot 5=30"), wtex(r"P=\frac{30}{84}=\frac{5}{14}", color=YEL)],
                 card=(T("TIKIMYBĖ", "PROBABILITY"), [MathTex(r"C_n^k=\frac{n!}{k!\,(n-k)!}", font_size=92, color=DARK),
                                                      fit(hand(T("palankūs ÷ visi", "favourable ÷ all"), 66, DARK), 6.8)],
                       "FORMULYNE YRA ✓", "REMEMBER THIS!", GREEN),
                 answer=wtex(r"P=\frac{5}{14}", size=120, color=YEL))


# =================== GRAFIKAS PARODO ATSAKYMĄ ===================
class Graph(WhiteBoard):
    SCRIPTS = VIDEOS
    BG = "paper_bg.png"

    def make_axes(self, xr, yr, yl=5.4, center=1.55):
        ax = Axes(x_range=xr, y_range=yr, x_length=7.6, y_length=yl,
                  axis_config={"color": INK, "stroke_width": 4, "include_ticks": True, "tick_size": 0.06},
                  tips=True).move_to(UP * center)
        return ax

    def label(self, tex, p, d=DOWN, size=48, color=INK, buff=0.15):
        return MathTex(tex, font_size=size, color=color).next_to(p, d, buff=buff)

    def run(self, task, axes, draw_fn, read_fn, algebra, card, answer):
        tag = fit(title(T("Pažiūrėk į grafiką", "Just look at the graph"), 84, TEAL)).move_to(UP * 6.6)

        self.seg("hook")
        self.write(tag, rt=0.8)

        self.seg("problem")
        fit(task, 8.2, 1.6).move_to(UP * 5.05)
        self.write(task, rt=1.0)

        self.seg("draw")
        self.draw(axes, rt=0.8)
        draw_fn(axes)

        self.seg("read")
        read_fn(axes)
        self.hand_away(0.3)

        self.seg("algebra")
        ys = [-2.3, -3.35, -4.4][:len(algebra)]
        for m, y in zip(algebra, ys):
            fit(m, 8.0, 0.95).move_to(UP * y)
            self.write(m, rt=0.8)
        self.hand_away(0.3)

        self.seg("rule")
        head, lines, slt, sen, scol = card
        c = self.rule_card(head, lines, slt, sen, stamp_color=scol, y=1.5)
        self.card_out(c)

        self.seg("finish")
        fit(answer, 7.0).move_to(DOWN * 5.65)
        self.write(answer, rt=0.7)
        self.boxed(answer, color=RED)

        self.outro(y=-6.95, lt="Ar pavyko? Rašyk ↓", en="Did you get it? Comment ↓")


def parab(x):
    return x * x - 4 * x + 3


class N19(Graph):   # liestinė
    VID = "n19"

    def construct(self):
        ax = self.make_axes([-1, 5, 1], [-3, 5, 1])

        def draw_fn(ax):
            cur = ax.plot(parab, x_range=[-0.45, 4.45], color=BLUE, stroke_width=7)
            self.draw(cur, rt=1.1)
            pts = VGroup(*[Dot(ax.c2p(x, y), radius=0.09, color=INK) for x, y in [(1, 0), (3, 0), (2, -1)]])
            self.add(pts)
            labs = VGroup(self.label("1", ax.c2p(1, 0), DOWN + LEFT * 0.6), self.label("3", ax.c2p(3, 0), DOWN + LEFT * 0.6),
                          self.label("(2;\,-1)", ax.c2p(2, -1), DOWN, size=44))
            self.write(labs, rt=0.6)

        def read_fn(ax):
            P = Dot(ax.c2p(3, 0), radius=0.13, color=ORANGE)
            self.play(FadeIn(P, scale=2), run_time=0.3)
            tan = ax.plot(lambda x: 2 * x - 6, x_range=[1.6, 4.4], color=RED, stroke_width=7)
            self.draw(tan, rt=0.8)
            h = DashedLine(ax.c2p(3, 0), ax.c2p(4, 0), color=GREEN, stroke_width=5)
            v = DashedLine(ax.c2p(4, 0), ax.c2p(4, 2), color=GREEN, stroke_width=5)
            self.draw(h, rt=0.3)
            self.write(self.label("1", h.get_center(), DOWN, color=GREEN, size=44), rt=0.2)
            self.draw(v, rt=0.3)
            self.write(self.label("2", v.get_center(), RIGHT, color=GREEN, size=44), rt=0.2)

        self.run(task=itex(r"f(x)=x^2-4x+3,\quad x_0=3", size=88), axes=ax, draw_fn=draw_fn, read_fn=read_fn,
                 algebra=[itex(r"f(3)=9-12+3=0", size=80), itex(r"f'(x)=2x-4,\quad f'(3)=2", size=80),
                          itex(r"y=0+2(x-3)", size=80)],
                 card=(T("LIESTINĖ", "TANGENT LINE"), [MathTex(r"y=f(a)+f'(a)(x-a)", font_size=88, color=DARK)],
                       "FORMULYNE YRA ✓", "REMEMBER THIS!", GREEN),
                 answer=itex(r"y=2x-6", size=120, color=INK))


class N20(Graph):   # kvadratinė nelygybė
    VID = "n20"

    def construct(self):
        ax = self.make_axes([-1, 5, 1], [-2, 5, 1])

        def draw_fn(ax):
            cur = ax.plot(parab, x_range=[-0.45, 4.45], color=BLUE, stroke_width=7)
            self.draw(cur, rt=1.1)
            self.add(Dot(ax.c2p(1, 0), radius=0.09, color=INK), Dot(ax.c2p(3, 0), radius=0.09, color=INK))
            self.write(VGroup(self.label("1", ax.c2p(1, 0), UP + LEFT * 0.5), self.label("3", ax.c2p(3, 0), UP + RIGHT * 0.5)), rt=0.4)

        def read_fn(ax):
            low = ax.plot(parab, x_range=[1, 3], color=GREEN, stroke_width=12)
            self.draw(low, rt=0.7)
            seg = Line(ax.c2p(1, 0), ax.c2p(3, 0), color=GREEN, stroke_width=14)
            self.draw(seg, rt=0.5)
            self.add(Dot(ax.c2p(1, 0), radius=0.12, color=GREEN), Dot(ax.c2p(3, 0), radius=0.12, color=GREEN))
            wl = Line(ax.c2p(-0.9, -0.35), ax.c2p(0.9, -0.35), color=RED, stroke_width=8)
            wr = Line(ax.c2p(3.1, -0.35), ax.c2p(4.9, -0.35), color=RED, stroke_width=8)
            self.draw(wl, wr, rt=0.5)
            xs = VGroup(*[title("✗", 70, RED).move_to(w.get_center() + DOWN * 0.45) for w in (wl, wr)])
            self.write(xs, rt=0.3)
            self.wait(0.6)
            self.play(FadeOut(VGroup(wl, wr, xs)), run_time=0.4)

        self.run(task=itex(r"x^2-4x+3\le 0", size=104), axes=ax, draw_fn=draw_fn, read_fn=read_fn,
                 algebra=[itex(r"x_1+x_2=4,\quad x_1\cdot x_2=3", size=80), itex(r"x_1=1,\quad x_2=3", size=84)],
                 card=(T("PARABOLĖ IR NELYGYBĖ", "PARABOLA AND INEQUALITY"),
                       [fit(hand(T("šakos aukštyn → neigiama tarp šaknų", "opens up → negative between the roots"), 62, DARK), 6.8)],
                       "FORMULYNE NĖRA!", "REMEMBER THIS!", RED),
                 answer=itex(r"x\in[1;\,3]", size=120, color=INK))


class N21(Graph):   # sin x = 1/2
    VID = "n21"

    def construct(self):
        ax = self.make_axes([0, 6.9, 1], [-1.4, 1.6, 0.5], yl=4.2, center=1.7)

        def draw_fn(ax):
            cur = ax.plot(np.sin, x_range=[0, 2 * PI], color=BLUE, stroke_width=7)
            self.draw(cur, rt=1.2)
            labs = VGroup(self.label(r"\pi", ax.c2p(PI, 0), DOWN + RIGHT * 0.3, size=44),
                          self.label(r"2\pi", ax.c2p(2 * PI, 0), UP, size=44),
                          self.label("1", ax.c2p(0, 1), LEFT, size=40), self.label("-1", ax.c2p(0, -1), LEFT, size=40))
            self.add(labs)
            line = DashedLine(ax.c2p(0, 0.5), ax.c2p(6.7, 0.5), color=ORANGE, stroke_width=6)
            self.draw(line, rt=0.6)
            self.write(self.label(r"y=\tfrac12", ax.c2p(6.7, 0.5), UP, color=ORANGE, size=46), rt=0.3)

        def read_fn(ax):
            for x, tex in [(PI / 6, r"\tfrac{\pi}{6}"), (5 * PI / 6, r"\tfrac{5\pi}{6}")]:
                d = Dot(ax.c2p(x, 0.5), radius=0.13, color=RED)
                self.play(FadeIn(d, scale=2), run_time=0.3)
                dl = DashedLine(ax.c2p(x, 0.5), ax.c2p(x, 0), color=RED, stroke_width=4)
                self.draw(dl, rt=0.3)
                self.write(self.label(tex, ax.c2p(x, 0), DOWN, color=RED, size=50), rt=0.3)

        self.run(task=itex(r"\sin x=\tfrac{1}{2},\quad x\in[0;\,2\pi]", size=96), axes=ax, draw_fn=draw_fn, read_fn=read_fn,
                 algebra=[itex(r"x_1=\tfrac{\pi}{6}", size=88), itex(r"x_2=\pi-\tfrac{\pi}{6}=\tfrac{5\pi}{6}", size=88)],
                 card=(T("SINUSO LYGTIS", "SINE EQUATION"), [MathTex(r"x=(-1)^n\arcsin a+\pi n", font_size=88, color=DARK)],
                       "FORMULYNE YRA ✓", "REMEMBER THIS!", GREEN),
                 answer=fit(hand(T("2 sprendiniai", "2 solutions"), 110, INK)))
