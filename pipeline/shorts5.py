"""Formatas „Rask klaidą“: languotas sąsiuvinis, mokinio sprendimas mėlynu tušinuku, mokytojo raudonas.
Paleidimas: VLANG=lt manim shorts5.py V7"""
from wb import *
from scripts5 import VIDEOS

PEN = "#1F4FB8"      # mėlynas tušinukas
TEACH = "#D7263D"    # mokytojo raudonas


def ptex(*s, size=92, color=PEN):
    return MathTex(*s, font_size=size, color=color)


class Notebook(WhiteBoard):
    SCRIPTS = VIDEOS
    BG = "notebook.png"


class V7(Notebook):   # 1/x <= 1
    VID = "v7"

    def construct(self):
        head = fitw(title(T("Rask klaidą", "Spot the mistake"), 104, TEACH)).move_to(UP * 6.0)
        sub = fitw(hand(T("VBE bandomasis, A kursas", "Inequalities, the classic trap"), 54, GREY)).next_to(head, DOWN, buff=0.15)
        task = ptex(r"\frac{1}{x}\le 1", size=104, color=INK).move_to(UP * 3.45)
        self.add(head, sub, task)

        # ---- mokinio sprendimas ----
        self.seg("hook")
        s1 = ptex(r"\frac{1}{x}\le 1", r"\;\;\big|\cdot x", size=100).move_to(UP * 1.45)
        s2 = ptex(r"1\le x", size=100).move_to(UP * 0.05)
        s3 = VGroup(hand(T("Ats.:", "Ans:"), 84, PEN), ptex(r"x\ge 1", size=104)).arrange(RIGHT, buff=0.25).move_to(DOWN * 1.05)
        self.write(s1, rt=0.9)
        self.write(s2, rt=0.6)
        self.write(s3, rt=0.7)
        self.hand_rest(0.3)

        self.seg("problem")
        self.play(Indicate(task, color=TEACH, scale_factor=1.12), run_time=0.8)

        self.seg("student")
        self.play(Indicate(s1[1], color=PEN, scale_factor=1.25), run_time=0.7)
        self.play(Indicate(s3, color=PEN, scale_factor=1.1), run_time=0.7)

        self.countdown(y=-2.4, lt="Sustabdyk ir rask klaidą…", en="Pause and find the mistake…")

        # ---- mokytojas ----
        self.seg("mistake")
        circ = Ellipse(width=s1[1].width + 0.6, height=s1[1].height + 0.5, color=TEACH, stroke_width=7).move_to(s1[1])
        self.draw(circ, rt=0.5)
        n1 = fitw(hand(T("x gali būti neigiamas!", "x could be negative!"), 74, TEACH)).move_to(DOWN * 2.25)
        self.write(n1, rt=0.8)
        n2 = fitw(hand(T("padauginus iš neigiamo ≤ virsta ≥", "times a negative: ≤ becomes ≥"), 62, TEACH), 7.8).next_to(n1, DOWN, buff=0.15)
        self.write(n2, rt=0.9)
        grade = title("0/2", 100, TEACH).move_to(RIGHT * 3.25 + UP * 0.05)
        self.write(grade, rt=0.5)

        self.seg("check")
        self.play(FadeOut(VGroup(n1, n2)), run_time=0.3)
        c1 = fitw(ptex(r"x=-2:\;\; \frac{1}{-2}=-0{,}5\le 1\;\checkmark", size=80, color=GREEN), 7.6).move_to(DOWN * 2.25)
        self.write(c1, rt=1.2)
        c2 = fitw(hand(T("tinka, bet atsakyme jo nėra!", "it works, but it's not in the answer!"), 64, TEACH)).next_to(c1, DOWN, buff=0.25)
        self.write(c2, rt=0.8)

        # ---- teisingas sprendimas ----
        self.seg("fix")
        self.play(FadeOut(VGroup(s1, s2, s3, circ, grade, c1, c2)), run_time=0.4)
        f1 = ptex(r"\frac{1}{x}-1\le 0", size=92, color=INK).move_to(UP * 1.35)
        f2 = ptex(r"\frac{1-x}{x}\le 0", size=92, color=INK).move_to(DOWN * 0.85)
        self.write(f1, rt=0.9)
        self.write(f2, rt=0.9)

        self.seg("intervals")
        nl = NumberLine(x_range=[-2, 3, 1], length=7.2, color=INK, stroke_width=4, include_ticks=False,
                        include_tip=True, tip_width=0.25, tip_height=0.25).move_to(DOWN * 2.6)
        p0, p1 = nl.n2p(0), nl.n2p(1)
        o0 = Circle(radius=0.13, color=TEACH, stroke_width=6).set_fill("#FDFCF6", 1).move_to(p0)
        o1 = Dot(p1, radius=0.13, color=GREEN)
        l0 = mtex("0", size=64).next_to(p0, DOWN, buff=0.3)
        l1 = mtex("1", size=64).next_to(p1, DOWN, buff=0.3)
        self.draw(nl, rt=0.6)
        self.write(o0, l0, rt=0.4)
        self.write(o1, l1, rt=0.4)
        signs = VGroup(mtex("-", size=90, color=GREEN).move_to(nl.n2p(-1) + UP * 0.55),
                       mtex("+", size=90, color=TEACH).move_to(nl.n2p(0.5) + UP * 0.55),
                       mtex("-", size=90, color=GREEN).move_to(nl.n2p(2) + UP * 0.55))
        self.write(signs, rt=0.8)
        left = Line(nl.n2p(-2), p0 + LEFT * 0.15, color=GREEN, stroke_width=14)
        right = Line(p1, nl.n2p(2.9), color=GREEN, stroke_width=14)
        self.draw(left, right, rt=0.8)

        self.seg("rule")
        self.play(FadeOut(VGroup(f1, f2)), VGroup(nl, o0, o1, l0, l1, signs, left, right).animate.shift(UP * 3.9), run_time=0.5)
        card = self.rule_card(T("NELYGYBĖS", "INEQUALITIES"),
                              [fitw(hand(T("nedaugink iš x, kurio ženklo nežinai", "don't multiply by x if its sign is unknown"), 60, DARK), 6.8),
                               fitw(hand(T("viską į vieną pusę + intervalai", "move all to one side + sign chart"), 60, DARK), 6.8)],
                              "FORMULYNE NĖRA!", "REMEMBER THIS!", stamp_color=TEACH, y=-1.7)

        self.seg("finish")
        self.card_out(card)
        ans = fitw(ptex(r"x\in(-\infty;\,0)\cup[1;\,+\infty)", size=92, color=INK), 7.4).move_to(DOWN * 1.5)
        self.write(ans, rt=1.2)
        self.boxed(ans)
        self.outro(-2.95, "Pastebėjai klaidą? Rašyk ↓", "Did you spot it? Comment ↓")
