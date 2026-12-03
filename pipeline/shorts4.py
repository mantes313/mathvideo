"""4–6 video balta lenta + ranka. Paleidimas: VLANG=lt manim shorts4.py V4"""
from wb import *
from scripts4 import VIDEOS


class Base(WhiteBoard):
    SCRIPTS = VIDEOS


# =====================================================================
class V4(Base):   # šachmatai
    VID = "v4"

    def construct(self):
        # pirmas kadras: iš karto matosi uždavinys
        head = fitw(title(T("Kiek partijų?", "How many games?"), 100)).move_to(UP * 5.5)
        c0 = UP * 1.6
        R = 2.2
        dots = VGroup(*[Dot(c0 + R * np.array([np.cos(TAU * k / 24 + PI / 2), np.sin(TAU * k / 24 + PI / 2), 0]),
                            radius=0.11, color=INK) for k in range(24)])
        sub = fitw(hand(T("24 šachmatininkai, kiekvienas su kiekvienu", "24 players, everyone plays everyone"), 58, GREY)).next_to(head, DOWN, buff=0.2)
        self.add(head, dots, sub)

        self.seg("hook")
        wrong = mtex(r"24\cdot 23=552", size=100, color=INK).move_to(DOWN * 2.0)
        q = title("?", 110, ORANGE).next_to(wrong, RIGHT, buff=0.2)
        self.write(wrong, q, rt=1.0)
        cr = cross_out(VGroup(wrong, q))
        self.draw(cr, rt=0.4)
        self.hand_rest(0.3)

        self.seg("problem")
        self.play(FadeOut(VGroup(wrong, q, cr)), run_time=0.3)
        p1 = fitw(hand(T("po 1 partiją. Kiek iš viso?", "once each. How many in total?"), 66, INK)).move_to(DOWN * 1.6)
        self.write(p1, rt=1.0)

        self.countdown(y=-2.6)

        self.seg("why_not")
        self.play(FadeOut(p1), run_time=0.3)
        fan = VGroup(*[Line(dots[0].get_center(), dots[k].get_center(), stroke_width=3, color=BLUE) for k in range(1, 24)])
        self.draw(fan, rt=1.4)
        n1 = fitw(hand(T("kiekvienas žaidžia 23 partijas", "each player plays 23 games"), 60, BLUE)).move_to(DOWN * 1.4)
        self.write(n1, rt=0.8)
        e1 = mtex(r"24\cdot 23=552", size=90).move_to(DOWN * 2.6)
        self.write(e1, rt=0.9)
        n2 = fitw(hand(T("bet kiekviena partija – 2 kartus!", "but every game counted twice!"), 60, RED)).next_to(e1, DOWN, buff=0.25)
        self.write(n2, rt=0.8)

        self.seg("picture")
        self.play(FadeOut(VGroup(fan, n1, n2)), e1.animate.set_opacity(0.35), run_time=0.4)
        a, b = dots[3], dots[16]
        la = title(T("A", "A"), 64, RED).next_to(a, LEFT, buff=0.15)
        lb = title(T("B", "B"), 64, GREEN).next_to(b, RIGHT, buff=0.15)
        self.write(la, lb, rt=0.6)
        ab = Arrow(a.get_center(), b.get_center(), buff=0.15, color=RED, stroke_width=6).shift(UL * 0.08)
        ba = Arrow(b.get_center(), a.get_center(), buff=0.15, color=GREEN, stroke_width=6).shift(DR * 0.08)
        self.draw(ab, rt=0.5)
        self.draw(ba, rt=0.5)
        same = mtex(r"A\text{–}B\;=\;B\text{–}A", size=84, color=INK).move_to(DOWN * 1.4)
        self.write(same, rt=0.8)

        self.seg("rule")
        self.play(FadeOut(VGroup(same, ab, ba, la, lb, e1)), run_time=0.3)
        card = self.rule_card(T("DERINIAI", "COMBINATIONS"),
                              [MathTex(r"C_n^2=\frac{n(n-1)}{2}", font_size=100, color=DARK)],
                              "FORMULYNE YRA ✓", "REMEMBER THIS!", stamp_color=GREEN, y=-1.2)

        self.seg("finish")
        self.card_out(card)
        ans = mtex(r"\frac{24\cdot 23}{2}=", "276", size=110).move_to(DOWN * 1.9)
        self.write(ans, rt=1.2)
        self.boxed(ans[1])
        self.outro(-3.5)


# =====================================================================
class V5(Base):   # bakterijos
    VID = "v5"

    def construct(self):
        head = fitw(title(T("Kiek bakterijų?", "How many bacteria?"), 100)).move_to(UP * 5.5)
        l1 = fitw(hand(T("10 bakterijų, kas parą ×4", "10 bacteria, ×4 every day"), 66, INK)).next_to(head, DOWN, buff=0.35)
        l2 = fitw(hand(T("Kiek po 10 parų?", "How many after 10 days?"), 66, INK)).next_to(l1, DOWN, buff=0.15)
        l3 = VGroup(hand(T("Užrašyk", "Write as"), 62, GREY), mtex(r"a\cdot 2^b", size=76, color=GREY),
                    hand(T(", a – nelyginis", ", a is odd"), 62, GREY)).arrange(RIGHT, buff=0.2).next_to(l2, DOWN, buff=0.15)
        fitw(l3)
        self.add(head, l1, l2, l3)

        self.seg("hook")
        bait = mtex(r"10\cdot 2^{20}", size=130).move_to(UP * 0.6)
        q = title("?", 120, ORANGE).next_to(bait, RIGHT, buff=0.2)
        self.write(bait, q, rt=0.9)
        no = fitw(hand(T("taško negausi!", "no points!"), 72, RED)).next_to(bait, DOWN, buff=0.3)
        self.write(no, rt=0.7)
        self.hand_rest(0.3)

        self.seg("problem")
        self.play(FadeOut(VGroup(bait, q, no)), run_time=0.3)
        self.play(Indicate(l3, color=ORANGE), run_time=0.8)

        self.countdown(y=-0.2)

        self.seg("step1")
        s1 = mtex(r"10\cdot 4^{10}", size=104).move_to(UP * 1.2)
        self.write(s1, rt=0.9)

        self.seg("step2")
        s2 = mtex(r"4^{10}=(2^2)^{10}=2^{20}", size=92).next_to(s1, DOWN, buff=0.5)
        self.write(s2, rt=1.2)
        s2b = mtex(r"10\cdot 2^{20}", size=104).next_to(s2, DOWN, buff=0.5)
        self.write(s2b, rt=0.8)

        self.seg("trap")
        ring = Ellipse(width=1.1, height=0.95, color=RED, stroke_width=7).move_to(s2b[0][0:2])
        self.draw(ring, rt=0.5)
        ev = fitw(hand(T("lyginis! (a turi būti nelyginis)", "even! (a must be odd)"), 62, RED)).next_to(s2b, DOWN, buff=0.3)
        self.write(ev, rt=0.9)

        self.seg("step3")
        self.play(FadeOut(VGroup(ev, ring)), run_time=0.3)
        s3 = mtex(r"10=5\cdot 2", size=92, color=BLUE).next_to(s2b, DOWN, buff=0.45)
        self.write(s3, rt=0.7)
        s4 = mtex(r"5\cdot 2\cdot 2^{20}=5\cdot 2^{21}", size=92).next_to(s3, DOWN, buff=0.45)
        self.write(s4, rt=1.1)

        self.seg("rule")
        card = self.rule_card(T("LAIPSNIAI", "POWERS"),
                              [MathTex(r"(a^m)^n=a^{m\cdot n}", font_size=96, color=DARK),
                               MathTex(r"a\cdot a^n=a^{n+1}", font_size=88, color=DARK)],
                              "FORMULYNE NĖRA!", "MEMORISE THIS!", y=-0.4)

        self.seg("finish")
        self.card_out(card)
        self.play(FadeOut(VGroup(s1, s2, s2b, s3)), s4.animate.move_to(UP * 0.8), run_time=0.5)
        ans = mtex(r"5\cdot 2^{21}", size=130).move_to(DOWN * 1.0)
        self.play(FadeOut(s4), run_time=0.2)
        self.write(ans, rt=0.9)
        self.boxed(ans)
        ab = mtex(r"a=5,\ b=21", size=80, color=BLUE).next_to(ans, DOWN, buff=0.5)
        self.write(ab, rt=0.7)
        self.outro(-3.4, "Pastebėjai spąstus? Rašyk ↓", "Did you spot the trap? Comment ↓")


# =====================================================================
class V6(Base):   # piramidė
    VID = "v6"

    def construct(self):
        head = fitw(title(T("Rask aukštinę", "Find the height"), 100)).move_to(UP * 5.5)
        # piramidė (perspektyva)
        c = UP * 0.9
        A_ = c + np.array([-2.3, -1.0, 0]); B_ = c + np.array([1.3, -1.0, 0])
        C_ = c + np.array([2.5, 0.4, 0]); D_ = c + np.array([-1.1, 0.4, 0])
        O_ = (A_ + C_) / 2
        E_ = O_ + UP * 3.0
        base_front = VGroup(Line(A_, B_), Line(B_, C_)).set_stroke(INK, 5)
        base_back = VGroup(DashedLine(C_, D_), DashedLine(D_, A_)).set_stroke(INK, 3)
        edges = VGroup(Line(E_, A_), Line(E_, B_), Line(E_, C_)).set_stroke(INK, 5)
        edge_d = DashedLine(E_, D_).set_stroke(INK, 3)
        pyr = VGroup(base_back, edge_d, base_front, edges)
        names = VGroup(*[hand(n, 56, INK).move_to(p + d) for n, p, d in
                         [("A", A_, DL * 0.3), ("B", B_, DR * 0.3), ("C", C_, RIGHT * 0.35), ("D", D_, UL * 0.3), ("E", E_, UP * 0.35)]])
        self.add(head, pyr, names)

        self.seg("hook")
        hq = title("?", 120, ORANGE).move_to(O_ + UP * 1.5 + RIGHT * 0.5)
        h1 = fitw(hand(T("paslėptas trikampis!", "a hidden triangle!"), 72, RED)).move_to(DOWN * 1.8)
        self.write(hq, rt=0.4)
        self.write(h1, rt=0.9)
        self.hand_rest(0.3)

        self.seg("problem")
        self.play(FadeOut(h1), run_time=0.3)
        bd = DashedLine(B_, D_).set_stroke(BLUE, 4)
        self.draw(bd, rt=0.5)
        t1 = mtex(r"BD=24", size=80, color=BLUE).move_to(DOWN * 1.6 + LEFT * 1.8)
        t2 = mtex(r"ED=13", size=80, color=RED).move_to(DOWN * 1.6 + RIGHT * 1.8)
        self.write(t1, rt=0.6)
        self.play(edge_d.animate.set_stroke(RED, 5), run_time=0.3)
        self.write(t2, rt=0.6)

        self.countdown(y=-2.7)

        self.seg("step1")
        ac = DashedLine(A_, C_).set_stroke(BLUE, 3)
        self.draw(ac, rt=0.5)
        od = Dot(O_, color=INK, radius=0.07)
        lo = hand("O", 52, INK).next_to(O_, DOWN, buff=0.12)
        h = DashedLine(E_, O_).set_stroke(ORANGE, 6)
        self.play(FadeOut(hq), run_time=0.2)
        self.add(od); self.write(lo, rt=0.3)
        self.draw(h, rt=0.6)
        half = mtex(r"OD=\tfrac{24}{2}=12", size=80, color=BLUE).move_to(DOWN * 2.6)
        self.write(half, rt=0.9)

        self.seg("step2")
        tri = Polygon(E_, O_, D_, stroke_width=0, fill_color=ORANGE, fill_opacity=0.25)
        ra = RightAngle(Line(O_, E_), Line(O_, D_), length=0.25, color=INK, quadrant=(1, 1))
        self.play(FadeIn(tri), run_time=0.4)
        self.draw(ra, rt=0.3)
        n2 = fitw(hand(T("statusis trikampis EOD", "right triangle EOD"), 62, ORANGE)).next_to(half, DOWN, buff=0.25)
        self.write(n2, rt=0.8)

        self.seg("step3")
        self.play(FadeOut(VGroup(t1, t2, half, n2)), run_time=0.3)
        p1 = mtex(r"EO^2=13^2-12^2", size=88).move_to(DOWN * 1.6)
        self.write(p1, rt=0.9)
        p2 = mtex(r"=169-144=25", size=88).next_to(p1, DOWN, buff=0.3)
        self.write(p2, rt=0.9)

        self.seg("rule")
        card = self.rule_card(T("PITAGORO TRIJETAI", "PYTHAGOREAN TRIPLES"),
                              [MathTex(r"3,\ 4,\ 5", font_size=92, color=DARK),
                               MathTex(r"5,\ 12,\ 13", font_size=92, color=DARK),
                               MathTex(r"8,\ 15,\ 17", font_size=80, color=DARK)],
                              "VERTA ŽINOTI!", "WORTH KNOWING!", stamp_color=BLUE, y=-0.6)

        self.seg("finish")
        self.card_out(card)
        self.play(FadeOut(VGroup(p1, p2)), run_time=0.3)
        ans = mtex(r"EO=\sqrt{25}=", "5", size=110).move_to(DOWN * 1.8)
        self.write(ans, rt=1.0)
        self.boxed(ans[1])
        self.outro(-3.3, "Žinojai šitą trikampį? Rašyk ↓", "Did you know this one? Comment ↓")
