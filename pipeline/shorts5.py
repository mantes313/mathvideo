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
        self.play(FadeOut(f1), f2.animate.scale(0.85).move_to(UP * 1.15), run_time=0.4)
        nl = NumberLine(x_range=[-2, 3, 1], length=7.2, color=INK, stroke_width=4, include_ticks=False,
                        include_tip=True, tip_width=0.25, tip_height=0.25).move_to(DOWN * 0.55)
        p0, p1 = nl.n2p(0), nl.n2p(1)
        o0 = Circle(radius=0.13, color=TEACH, stroke_width=6).set_fill("#FDFCF6", 1).move_to(p0)
        o1 = Dot(p1, radius=0.13, color=GREEN)
        l0 = mtex("0", size=60).next_to(p0, DOWN, buff=0.25)
        l1 = mtex("1", size=60).next_to(p1, DOWN, buff=0.25)
        self.draw(nl, rt=0.5)
        self.write(o0, l0, rt=0.35)
        self.write(o1, l1, rt=0.35)

        self.seg("signs")
        tests = [(-1, r"x=-1:\;\; 2/(-1)=-2", GREEN, "-"),
                 (0.5, r"x=0{,}5:\;\; 0{,}5/0{,}5=1", TEACH, "+"),
                 (2, r"x=2:\;\; (-1)/2=-0{,}5", GREEN, "-")]
        rows, signs = VGroup(), VGroup()
        for i, (xv, tx, col, sg) in enumerate(tests):
            r = VGroup(mtex(tx, size=56, color=col), mtex(r"\Rightarrow", sg, size=62, color=col)).arrange(RIGHT, buff=0.25)
            r.move_to(DOWN * (1.75 + 0.68 * i))
            dot = Dot(nl.n2p(xv), radius=0.08, color=col)
            self.add(dot)
            self.write(r, rt=0.55)
            sym = mtex(sg, size=90, color=col).move_to(nl.n2p(xv if xv != 2 else 2) + UP * 0.5)
            self.write(sym, rt=0.25)
            self.remove(dot)
            rows.add(r); signs.add(sym)
        left = Line(nl.n2p(-2), p0 + LEFT * 0.15, color=GREEN, stroke_width=14)
        right = Line(p1, nl.n2p(2.9), color=GREEN, stroke_width=14)
        self.draw(left, right, rt=0.5)

        self.seg("rule")
        self.play(FadeOut(VGroup(f2, rows)), VGroup(nl, o0, o1, l0, l1, signs, left, right).animate.shift(UP * 2.15), run_time=0.45)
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


# =====================================================================
# Bendras „Rask klaidą“ šablonas (10 segmentų: hook, problem, student, try, mistake, check, fix, rule, finish, outro)
def numline(scene, y, lo, hi, points, bars, unit=None):
    """Skaičių tiesė: points=[(v, tex, uždaras?)], bars=[(a, b, spalva, aukštis)] (a/b gali būti None = iki krašto)."""
    W = 7.6
    unit = unit or W / (hi - lo)
    X = lambda v: (v - (lo + hi) / 2) * unit
    axis = Arrow(np.array([-W / 2 - 0.1, y, 0]), np.array([W / 2 + 0.25, y, 0]), buff=0, color=INK, stroke_width=4,
                 max_tip_length_to_length_ratio=0.03)
    scene.draw(axis, rt=0.4)
    grp = VGroup(axis)
    for (a, b, col, h) in bars:
        xa = X(a) if a is not None else -W / 2
        xb = X(b) if b is not None else W / 2
        bar = Line(np.array([xa, y + h, 0]), np.array([xb, y + h, 0]), color=col, stroke_width=12)
        scene.draw(bar, rt=0.5); grp.add(bar)
    for (v, tex, closed) in points:
        d = Dot(np.array([X(v), y, 0]), radius=0.1, color=INK) if closed else \
            Circle(radius=0.1, color=INK, stroke_width=4).set_fill("#FFFFFF", 1).move_to(np.array([X(v), y, 0]))
        lab = MathTex(tex, font_size=56, color=INK).next_to(d, DOWN, buff=0.18)
        scene.add(d); scene.write(lab, rt=0.25); grp.add(d, lab)
    return grp


class Klaida(Notebook):
    SUB = ("VBE bandomasis, A kursas", "The classic trap")

    def run(self, task, student, err, notes, check, fix, card, answer, check_fn=None, ys=(1.45, 0.05, -1.05), fys=None, strikes=(), after_fix=None):
        head = fitw(title(T("Rask klaidą", "Spot the mistake"), 104, TEACH)).move_to(UP * 6.0)
        sub = fitw(hand(T(*self.SUB), 54, GREY)).next_to(head, DOWN, buff=0.15)
        tk = fitw(task, 8.2).move_to(UP * 3.45)
        self.add(head, sub, tk)

        self.seg("hook")
        lines = []
        for i, ln in enumerate(student):
            ln.move_to(UP * ys[i]); fitw(ln, 7.4)
            self.write(ln, rt=0.7); lines.append(ln)
        self.hand_rest(0.3)

        self.seg("problem")
        self.play(Indicate(tk, color=TEACH, scale_factor=1.1), run_time=0.8)

        self.seg("student")
        self.play(Indicate(lines[-1], color=PEN, scale_factor=1.1), run_time=0.8)

        self.countdown(y=-2.4, lt="Sustabdyk ir rask klaidą…", en="Pause and find the mistake…")

        self.seg("mistake")
        li, pi = err
        tgt = lines[li][pi] if pi is not None else lines[li]
        circ = Ellipse(width=tgt.width + 0.6, height=tgt.height + 0.5, color=TEACH, stroke_width=7).move_to(tgt)
        self.draw(circ, rt=0.5)
        n1 = fitw(hand(notes[0], 72, TEACH), 7.8).move_to(DOWN * 2.25)
        self.write(n1, rt=0.8)
        grade = title("0/2", 76, TEACH).next_to(lines[-1], RIGHT, buff=0.3)
        over = grade.get_right()[0] - 4.05
        if over > 0:
            self.play(lines[-1].animate.shift(LEFT * over), run_time=0.2)
            grade.shift(LEFT * over)
        self.write(grade, rt=0.5)
        n2 = None
        if len(notes) > 1:
            n2 = fitw(hand(notes[1], 60, TEACH), 7.8).next_to(n1, DOWN, buff=0.15)
            self.write(n2, rt=0.8)

        self.seg("check")
        self.play(FadeOut(VGroup(n1, *( [n2] if n2 else []))), run_time=0.3)
        extra = VGroup()
        if check_fn:
            extra = check_fn()
        else:
            c1 = fitw(check[0], 7.6).move_to(DOWN * 2.2)
            self.write(c1, rt=1.0)
            c2 = fitw(hand(check[1], 62, TEACH), 7.8).next_to(c1, DOWN, buff=0.22)
            self.write(c2, rt=0.7)
            extra = VGroup(c1, c2)

        self.seg("fix")
        self.play(FadeOut(VGroup(*lines, circ, grade, extra)), run_time=0.4)
        if fys is None:
            n = len(fix)
            step = 1.5 if n <= 3 else 1.3
            top = 1.5 if n <= 3 else 2.3
            fys = [top - i * step for i in range(n)]
        fx = []
        for i, f in enumerate(fix):
            fitw(f, 7.6).move_to(UP * fys[i])
            self.write(f, rt=0.8); fx.append(f)
            for (li, pi) in strikes:
                if li == i:
                    part = f[pi]
                    st = Line(part.get_corner(DL) + LEFT * 0.05, part.get_corner(UR) + RIGHT * 0.05, color=TEACH, stroke_width=7)
                    self.draw(st, rt=0.4); fx.append(st)
        if after_fix:
            fx.append(after_fix())

        self.seg("rule")
        self.play(FadeOut(VGroup(*fx)), run_time=0.3)
        c = self.rule_card(*card, y=0.2)

        self.seg("finish")
        self.card_out(c)
        ans = fitw(answer, 7.4).move_to(DOWN * 0.6)
        self.write(ans, rt=1.0)
        self.boxed(ans)
        self.outro(-2.3, "Pastebėjai klaidą? Rašyk ↓", "Did you spot it? Comment ↓")


class V8(Klaida):   # 5 + sqrt((7-x)^2), x > 7
    VID = "v8"

    def construct(self):
        L = T("kai", "if")
        self.run(
            task=VGroup(ptex(r"5+\sqrt{(7-x)^2}", size=96, color=INK), hand(f"{L} x > 7", 70, INK)).arrange(RIGHT, buff=0.35),
            student=[ptex(r"5+", r"\sqrt{(7-x)^2}", size=96), ptex(r"=5+", r"7-x", size=96),
                     VGroup(hand(T("Ats.:", "Ans:"), 84, PEN), ptex(r"12-x", size=100)).arrange(RIGHT, buff=0.25)],
            err=(1, 1),
            notes=[T("√(a²) = |a|, ne a!", "√(a²) = |a|, not a!"), T("7 − x < 0, kai x > 7", "7 − x < 0 when x > 7")],
            check=[ptex(r"x=10:\;\; 5+\sqrt{9}=8,\;\; 12-10=2", size=80, color=GREEN),
                   T("8 ≠ 2, atsakymas neteisingas!", "8 ≠ 2, the answer is wrong!")],
            fix=[ptex(r"\sqrt{(7-x)^2}=|7-x|", size=96, color=INK),
                 ptex(r"x>7\;\Rightarrow\; |7-x|=x-7", size=92, color=INK),
                 ptex(r"5+x-7=x-2", size=96, color=INK)],
            card=(T("ŠAKNIS IŠ KVADRATO", "ROOT OF A SQUARE"), [MathTex(r"\sqrt{a^2}=|a|", font_size=110, color=DARK)],
                  "FORMULYNE NĖRA!", "REMEMBER THIS!", TEACH),
            answer=ptex(r"x-2", size=120, color=INK))


class V9(Klaida):   # (x+3) sqrt(x+2) = 0
    VID = "v9"

    def construct(self):
        self.run(
            task=ptex(r"(x+3)\sqrt{x+2}=0", size=100, color=INK),
            student=[ptex(r"x+3=0\;\;\text{arba}\;\;\sqrt{x+2}=0" if LANG == "lt" else r"x+3=0\;\;\text{or}\;\;\sqrt{x+2}=0", size=80),
                     ptex(r"x=-3,\;\; x=-2", size=96),
                     VGroup(hand(T("Ats.:", "Ans:"), 84, PEN), ptex(r"-3;\;-2", size=100)).arrange(RIGHT, buff=0.25)],
            err=(1, None),
            notes=[T("pamiršta apibrėžimo sritis!", "the domain is missing!"), T("pošaknis turi būti ≥ 0", "under the root must be ≥ 0")],
            check=[ptex(r"x=-3:\;\; \sqrt{-3+2}=\sqrt{-1}", size=84, color=TEACH),
                   T("tokios šaknies nėra!", "that root doesn't exist!")],
            fix=[ptex(r"x+2\ge 0\;\Rightarrow\; x\ge -2", size=96, color=INK),
                 ptex(r"x=-3<-2\;\;\times", size=96, color=TEACH),
                 ptex(r"x=-2\;\;\checkmark", size=96, color=GREEN)],
            card=(T("LYGTIS SU ŠAKNIMI", "EQUATIONS WITH ROOTS"),
                  [fitw(hand(T("pirmiausia apibrėžimo sritis", "write the domain first"), 62, DARK), 6.8),
                   MathTex(r"\sqrt{A}\;\Rightarrow\; A\ge 0", font_size=96, color=DARK)],
                  "FORMULYNE NĖRA!", "REMEMBER THIS!", TEACH),
            answer=ptex(r"x=-2", size=120, color=INK))


def ats(tex, size=96):
    return VGroup(hand(T("Ats.:", "Ans:"), 80, PEN), ptex(tex, size=size)).arrange(RIGHT, buff=0.25)


class V12(Klaida):   # 5th root of cube root of 7^2
    VID = "v12"

    def construct(self):
        self.run(
            task=ptex(r"\sqrt[5]{\sqrt[3]{7^2}}=7^{\,?}", size=100, color=INK),
            student=[ptex(r"\sqrt[5]{\sqrt[3]{7^2}}=", r"\sqrt[5+3]{7^2}", size=92), ptex(r"=7^{\frac{2}{8}}=7^{\frac{1}{4}}", size=92), ats(r"7^{\frac14}")],
            err=(0, 1),
            notes=[T("rodikliai dauginasi, ne sudedami!", "the indices multiply, not add!")],
            check=[ptex(r"\sqrt[5]{\sqrt[3]{49}}\approx 1{,}30,\;\; 7^{\frac14}\approx 1{,}63", size=80, color=GREEN), T("skaičiai nesutampa!", "the numbers don't match!")],
            fix=[ptex(r"\sqrt[3]{7^2}=7^{\frac{2}{3}}", size=92, color=INK), ptex(r"\left(7^{\frac{2}{3}}\right)^{\frac{1}{5}}=7^{\frac{2}{3}\cdot\frac{1}{5}}", size=84, color=INK),
                 ptex(r"=7^{\frac{2}{15}}", size=96, color=INK)],
            fys=(1.6, -0.25, -2.1),
            card=(T("ŠAKNIS IŠ ŠAKNIES", "ROOT OF A ROOT"), [MathTex(r"\sqrt[n]{\sqrt[m]{a}}=\sqrt[n\cdot m]{a}", font_size=96, color=DARK)],
                  "FORMULYNE NĖRA!", "REMEMBER THIS!", TEACH),
            answer=ptex(r"7^{\frac{2}{15}}", size=130, color=INK))


class V15(Klaida):   # 4-digit numbers from 0,2,3,5,6,8
    VID = "v15"

    def construct(self):
        self.run(
            task=VGroup(hand(T("Keturženkliai iš", "4-digit numbers from"), 64, INK), ptex(r"\{0,2,3,5,6,8\}", size=84, color=INK)).arrange(RIGHT, buff=0.25),
            student=[fitw(hand(T("skaitmenys nesikartoja", "no repeated digits"), 62, PEN)), ptex(r"6", r"\cdot 5\cdot 4\cdot 3", size=100), ats(r"360")],
            err=(1, 0),
            notes=[T("pirmas skaitmuo negali būti 0!", "the first digit can't be 0!")],
            check=[ptex(r"0235", size=96, color=TEACH), T("tai triženklis, bet buvo suskaičiuotas!", "that's a 3-digit number, but it was counted!")],
            fix=[fitw(hand(T("1-as skaitmuo: 5 variantai (be 0)", "1st digit: 5 options (not 0)"), 62, INK), 7.4),
                 ptex(r"5\cdot 5\cdot 4\cdot 3", size=100, color=INK), ptex(r"=300", size=110, color=GREEN)],
            card=(T("KOMBINATORIKA", "COUNTING"), [fitw(hand(T("pirma pildyk vietą su apribojimu", "fill the restricted spot first"), 62, DARK), 6.8)],
                  "FORMULYNE NĖRA!", "REMEMBER THIS!", TEACH),
            answer=ptex(r"300", size=130, color=INK))


class V10(Klaida):   # sin a, kai cos a = 12/13, 3pi/2 < a < 2pi
    VID = "v10"

    def circle_check(self):
        c0 = DOWN * 3.45 + LEFT * 2.0
        R = 0.75
        ax = VGroup(Line(c0 + LEFT * 1.1, c0 + RIGHT * 1.1), Line(c0 + DOWN * 1.05, c0 + UP * 1.05)).set_stroke(INK, 3)
        circ = Circle(radius=R, color=INK, stroke_width=4).move_to(c0)
        q4 = Sector(radius=R, angle=PI / 2, start_angle=-PI / 2, color=GREEN, fill_opacity=0.3, stroke_width=0)
        q4.shift(c0 - q4.get_corner(UL))
        l1 = MathTex(r"\tfrac{3\pi}{2}", font_size=50, color=TEACH).next_to(c0 + DOWN * R, DOWN + LEFT * 0.2, buff=0.1)
        l2 = MathTex(r"2\pi", font_size=50, color=TEACH).next_to(c0 + RIGHT * R, UP + RIGHT * 0.2, buff=0.1)
        ang = -np.arccos(12 / 13)
        pt = c0 + R * np.array([np.cos(ang), np.sin(ang), 0])
        dot = Dot(pt, radius=0.09, color=TEACH)
        drop = DashedLine(pt, np.array([pt[0], c0[1], 0]), color=TEACH, stroke_width=4)
        self.draw(ax, circ, rt=0.6)
        self.write(l1, l2, rt=0.5)
        self.play(FadeIn(q4), run_time=0.3)
        self.write(dot, rt=0.2)
        self.draw(drop, rt=0.3)
        lab1 = ptex(r"\tfrac{3\pi}{2}<\alpha<2\pi", size=64, color=INK)
        lab2 = hand(T("→ IV ketvirtis", "→ quadrant IV"), 58, TEACH)
        lab3 = hand(T("sin α < 0", "sin α < 0"), 62, TEACH)
        lab = VGroup(lab1, lab2, lab3).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to(DOWN * 3.35 + RIGHT * 1.75)
        fitw(lab, 3.6)
        for m in lab:
            self.write(m, rt=0.5)
        return VGroup(ax, circ, q4, l1, l2, dot, drop, lab)

    def construct(self):
        self.run(
            task=VGroup(ptex(r"\cos\alpha=\frac{12}{13},", size=90, color=INK), ptex(r"\frac{3\pi}{2}<\alpha<2\pi", size=90, color=INK)).arrange(RIGHT, buff=0.35),
            student=[ptex(r"\sin^2\alpha=1-\frac{144}{169}=\frac{25}{169}", size=72),
                     ptex(r"\sin\alpha=", r"\frac{5}{13}", size=80),
                     VGroup(hand(T("Ats.:", "Ans:"), 80, PEN), ptex(r"\frac{5}{13}", size=84)).arrange(RIGHT, buff=0.25)],
            err=(1, 1),
            notes=[T("šaknis duoda ± !", "a square root gives ± !")],
            check=None,
            check_fn=self.circle_check,
            fix=[ptex(r"\sin\alpha=\pm\sqrt{\frac{25}{169}}=\pm\frac{5}{13}", size=88, color=INK),
                 VGroup(ptex(r"\tfrac{3\pi}{2}<\alpha<2\pi\;\Rightarrow", size=88, color=INK), hand(T("IV ketv.", "quadrant IV"), 66, INK)).arrange(RIGHT, buff=0.2),
                 ptex(r"\sin\alpha<0\;\Rightarrow\;\sin\alpha=-\frac{5}{13}", size=88, color=TEACH)],
            card=(T("SINUSAS IR KOSINUSAS", "SINE AND COSINE"),
                  [MathTex(r"\sin^2\alpha+\cos^2\alpha=1", font_size=92, color=DARK),
                   fitw(hand(T("ženklą lemia ketvirtis!", "the quadrant decides the sign!"), 62, DARK), 6.8)],
                  "FORMULYNE YRA ✓", "REMEMBER THIS!", GREEN),
            answer=ptex(r"\sin\alpha=-\frac{5}{13}", size=110, color=INK),
            ys=(2.15, 0.45, -1.4))


class V11(Klaida):   # cos(a+4pi)+cos(-a)
    VID = "v11"

    def construct(self):
        self.run(
            task=ptex(r"\cos(\alpha+4\pi)+\cos(-\alpha)", size=96, color=INK),
            student=[ptex(r"=\cos\alpha+", r"\cos(-\alpha)", size=92), ptex(r"=\cos\alpha", r"-\cos\alpha", size=92), ats(r"0")],
            err=(1, 1),
            notes=[T("cos(−α) = cos α!", "cos(−α) = cos α!"), T("kosinusas lyginis", "cosine is even")],
            check=[ptex(r"\alpha=0:\;\; \cos 0+\cos 0=2", size=84, color=GREEN), T("2 ≠ 0, atsakymas neteisingas!", "2 ≠ 0, the answer is wrong!")],
            fix=[ptex(r"\cos(\alpha", r"+4\pi", r")=\cos\alpha", size=92, color=INK),
                 fitw(hand(T("4π = 2 · 2π, o periodas 2π", "4π = 2 · 2π, the period is 2π"), 62, TEACH), 7.4),
                 ptex(r"\cos(-\alpha)=\cos\alpha", size=92, color=INK),
                 ptex(r"\cos\alpha+\cos\alpha=2\cos\alpha", size=92, color=INK)],
            strikes=[(0, 1)],
            card=(T("LYGINUMAS IR PERIODAS", "EVEN AND PERIODIC"), [MathTex(r"\cos(-\alpha)=\cos\alpha", font_size=86, color=DARK),
                                                   MathTex(r"\cos(\alpha+2\pi k)=\cos\alpha", font_size=86, color=DARK)],
                  "FORMULYNE NĖRA!", "REMEMBER THIS!", TEACH),
            answer=ptex(r"2\cos\alpha", size=120, color=INK))


class V13(Klaida):   # domain of log(x+3)+log(7-x)
    VID = "v13"

    def construct(self):
        arba = r"\;\text{arba}\;" if LANG == "lt" else r"\;\text{or}\;"
        self.run(
            task=ptex(r"f(x)=\log_{0{,}2}(x+3)+\log_{0{,}2}(7-x)", size=80, color=INK),
            student=[ptex(r"x+3>0,\;\; 7-x>0", size=92), ptex(r"x>-3", arba, r"x<7", size=92), ats(r"x\in\mathbb{R}")],
            err=(1, 1),
            notes=[T("ne „arba“, o „ir“!", "not “or” but “and”!"), T("abu logaritmai turi egzistuoti", "both logs must exist")],
            check=[ptex(r"x=10:\;\; \log_{0{,}2}(7-10)=\log_{0{,}2}(-3)", size=76, color=TEACH), T("tokio logaritmo nėra!", "that log doesn't exist!")],
            fix=[ptex(r"x+3>0\;\Rightarrow\;x>-3", size=92, color=INK),
                 ptex(r"7-x>0\;\Rightarrow\;x<7", size=92, color=INK)],
            fys=(2.3, 0.9),
            after_fix=lambda: numline(self, -1.2, -6, 10, [(-3, "-3", False), (7, "7", False)],
                                      [(-3, None, BLUE, 0.45), (None, 7, ORANGE, 0.75), (-3, 7, GREEN, 0.0)]),
            card=(T("APIBRĖŽIMO SRITIS", "DOMAIN"), [fitw(hand(T("kelios sąlygos kartu → sankirta", "conditions together → intersection"), 62, DARK), 6.8),
                                                     MathTex(r"\log_a b:\;\; b>0", font_size=90, color=DARK)],
                  "FORMULYNE NĖRA!", "REMEMBER THIS!", TEACH),
            answer=ptex(r"x\in(-3;\,7)", size=120, color=INK))


class V14(Klaida):   # log_0.2 inequality
    VID = "v14"

    def construct(self):
        arba = r"\;\text{arba}\;" if LANG == "lt" else r"\;\text{or}\;"
        flip = VGroup(ptex(r"0{,}2<1\;\Rightarrow", size=92, color=TEACH),
                      hand(T("ženklas apsiverčia", "the sign flips"), 72, TEACH)).arrange(RIGHT, buff=0.25)
        self.run(
            task=ptex(r"\log_{0{,}2}\big((x+3)(7-x)\big)\ge\log_{0{,}2}16", size=76, color=INK),
            student=[ptex(r"(x+3)(7-x)", r"\ge", r"16", size=92), ptex(r"x^2-4x-5\le 0", size=92), ats(r"x\in[-1;\,5]", size=64)],
            err=(0, 1),
            notes=[T("0,2 < 1 → ženklas apsiverčia!", "0.2 < 1 → the sign flips!")],
            check=[ptex(r"x=0:\;\; \log_{0{,}2}21<\log_{0{,}2}16", size=84, color=TEACH), T("0 netinka, bet atsakyme yra!", "0 fails, but it's in the answer!")],
            fix=[flip,
                 ptex(r"(x+3)(7-x)", r"\le", r"16", size=88, color=INK).set_color_by_tex(r"\le", TEACH),
                 ptex(r"x\le -1", arba, r"x\ge 5", size=88, color=INK),
                 VGroup(hand(T("sritis:", "domain:"), 66, INK), ptex(r"-3<x<7", size=88, color=INK)).arrange(RIGHT, buff=0.25)],
            fys=(2.35, 1.2, 0.05, -1.1),
            after_fix=lambda: numline(self, -2.75, -5, 9, [(-3, "-3", False), (-1, "-1", True), (5, "5", True), (7, "7", False)],
                                      [(-3, 7, GREY, 0.55), (-3, -1, GREEN, 0.0), (5, 7, GREEN, 0.0)]),
            card=(T("LOGARITMINĖ NELYGYBĖ", "LOG INEQUALITY"), [MathTex(r"0<a<1:\;\; \log_a u\ge\log_a v\;\Leftrightarrow\; u\le v", font_size=70, color=DARK)],
                  "FORMULYNE NĖRA!", "REMEMBER THIS!", TEACH),
            answer=ptex(r"x\in(-3;\,-1]\cup[5;\,7)", size=100, color=INK))
