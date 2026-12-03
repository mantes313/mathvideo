"""Trys lentos stiliaus video (LT/EN). Paleidimas: VLANG=lt manim shorts3.py V1
Be balso: trukmės = animacija + pauzė skaitymui. Su balsu: įdėk timings_<vid>_<lang>.json (sekundės kiekvienam segmentui)."""
import json
import board
from board import *
from scripts3 import VIDEOS

board.BOTTOM = -3.4
RED = "#EF5B5B"
GRN = "#7BE495"
DARK = "#262626"
SANS = "Fira Sans"


def fitw(m, w=8.0):
    return m.scale_to_fit_width(min(m.width, w))


class VoiceBoard(Board):
    VID = ""

    def setup(self):
        super().setup()
        self.segs = {s["key"]: s for s in VIDEOS[self.VID]}
        path = os.path.join(HERE, f"timings_{self.VID}_{LANG}.json")
        self.real = json.load(open(path)) if os.path.exists(path) else None
        self.marks, self._cur = {}, None

    def seg(self, key):
        if self._cur:
            el = self.renderer.time - self._t0
            need = (self.real[self._cur] + 0.35) if self.real else 0
            rem = max(need - el, 0 if self.real else self.segs[self._cur]["pad"])
            if rem > 0.04:
                self.wait(rem)
        self._cur = key
        if key:
            self._t0 = self.renderer.time
            self.marks[key] = round(self.renderer.time, 3)

    def finish_marks(self):
        self.seg(None)
        self.wait(0.3)
        json.dump(self.marks, open(os.path.join(HERE, f"marks_{self.VID}_{LANG}.json"), "w"), indent=1)

    # --- bendros dalys ---
    def countdown(self, y=-1.2):
        self.seg("try")
        th = hand(T("Pabandyk pats…", "Try it yourself…"), 70, CBLU).move_to(UP * y)
        self.play(FadeIn(th), run_time=0.3)
        for k in (3, 2, 1):
            n = hand(str(k), 120, CYEL).next_to(th, DOWN, buff=0.25)
            self.add_sound(A("tick.wav"))
            self.add(n); self.wait(0.9); self.remove(n)
        self.play(FadeOut(th), run_time=0.2)

    def rule_card(self, title, lines, stamp_lt, stamp_en, good=False, y=-0.6, hold=2.0):
        note = RoundedRectangle(width=7.6, height=1.6 + 1.15 * len(lines), corner_radius=0.12,
                                fill_color="#F7E27C", fill_opacity=0.97, stroke_width=0)
        nt = Text(title, font=SANS, font_size=44, color=DARK, weight=BOLD)
        body = VGroup(nt, *lines).arrange(DOWN, buff=0.3)
        fitw(body, 7.0)
        card = VGroup(note, body.move_to(note)).rotate(-2.5 * DEGREES).move_to(UP * y)
        self.add_sound(A("whoosh.wav"))
        self.play(FadeIn(card, shift=LEFT * 6), run_time=0.6)
        self.wait(hold)
        col = GRN if good else RED
        st = Text(T(stamp_lt, stamp_en), font=SANS, font_size=42, color=col, weight=BOLD)
        stamp = VGroup(SurroundingRectangle(st, color=col, buff=0.18, stroke_width=6), st)
        stamp.rotate(9 * DEGREES).move_to(card.get_bottom() + UP * 0.05 + RIGHT * 1.3)
        if stamp.get_right()[0] > 4.1:
            stamp.shift(LEFT * (stamp.get_right()[0] - 4.1))
        self.add_sound(A("pop.wav"))
        self.play(FadeIn(stamp, scale=1.8), run_time=0.35)
        self.wait(1.4)
        return VGroup(card, stamp)

    def card_out(self, card):
        self.add_sound(A("whoosh.wav"))
        self.play(FadeOut(card, shift=RIGHT * 6), run_time=0.5)

    def boxed(self, m):
        box = chalk_box(m, buff=0.18)
        self.chalk_snd(0.6)
        self.play(Create(box), m.animate.set_color(CYEL), run_time=0.6)
        self.add_sound(A("ding.wav"))
        self.play(Indicate(VGroup(m, box), color=CYEL, scale_factor=1.1), run_time=0.8)
        return box

    def outro(self, anchor_y):
        self.seg("outro")
        end = fitw(hand(T("Rašyk komentaruose ↓", "Comment your answer ↓"), 76, CBLU)).move_to(UP * anchor_y)
        self.add_sound(A("pop.wav"))
        self.play(FadeIn(end, shift=UP * 0.3), run_time=0.4)
        self.finish_marks()


# =====================================================================
class V1(VoiceBoard):
    VID = "v1"

    def construct(self):
        self.seg("hook")
        h1 = fitw(hand(T("Bijai egzamino?", "Scared of algebra?"), 130)).move_to(UP * 2.2)
        self.write(h1, rt=0.8); self.wait(0.6)
        h2 = fitw(hand(T("Atrodo baisiai…", "Looks scary…"), 84, CBLU)).next_to(h1, DOWN, buff=0.5)
        self.write(h2, rt=0.7); self.wait(0.4)
        h3 = fitw(hand(T("bet tik 3 eilutės!", "but it's just 3 lines!"), 92, CYEL)).next_to(h2, DOWN, buff=0.35)
        self.write(h3, rt=0.8)

        self.seg("problem")
        self.add_sound(A("whoosh.wav"))
        self.play(FadeOut(VGroup(h1, h2, h3), shift=UP), run_time=0.4)
        title = hand(T("Rask abc", "Find abc"), 110, CYEL).move_to(UP * 5.25).align_to(np.array([LEFT_X, 0, 0]), LEFT)
        cond = hand("(a, b, c > 0)", 64, CBLU).next_to(title, RIGHT, buff=0.35).align_to(title, DOWN)
        if cond.get_right()[0] > 4.0:
            cond.next_to(title, DOWN, buff=0.1).align_to(title, LEFT)
        self.content.add(title, cond)
        self.write(title, cond, rt=0.8)
        e1 = ctex("a^2", "b^3", "c^4", "=", "5^{10}")
        e2 = ctex("a^2", "b", "=", "5^{6}")
        self.step(e1, gap=0.5, x=LEFT_X + 0.6, rt=0.9)
        e2.next_to(e1, DOWN, buff=0.4).align_to(e1, LEFT)
        e2.shift(RIGHT * (e1[3].get_center()[0] - e2[2].get_center()[0]))
        self.content.add(e2)
        self.write(e2, rt=0.8)

        self.countdown(y=-0.9)

        self.seg("why_not")
        w1 = fitw(hand(T("2 lygybės, 3 nežinomieji", "2 equations, 3 unknowns"), 70, CPNK)).move_to(DOWN * 0.7)
        w2 = fitw(hand(T("a, b, c atskirai – nerasim", "a, b, c separately? No way"), 64, CPNK)).next_to(w1, DOWN, buff=0.25)
        self.write(w1, rt=0.9); self.write(w2, rt=0.9)
        cross = VGroup(Line(w2.get_corner(UL), w2.get_corner(DR)), Line(w2.get_corner(DL), w2.get_corner(UR))).set_stroke(RED, 8)
        self.chalk_snd(0.6); self.play(Create(cross), run_time=0.5)

        self.seg("idea")
        self.play(FadeOut(VGroup(w1, w2, cross)), run_time=0.4)
        k0 = 4 if LANG == "lt" else 4   # „Rask abc“ / „Find abc“ – abc yra paskutiniai 3 simboliai
        abc = title[-3:]
        ring = Ellipse(width=abc.width + 0.7, height=abc.height + 0.6, color=CYEL, stroke_width=6).move_to(abc)
        self.content.add(ring)
        self.chalk_snd(0.6); self.play(Create(ring), run_time=0.6)
        i1 = hand(T("reikia tik sandaugos", "we only need the product"), 66, CYEL).move_to(DOWN * 0.7)
        i2 = hand(T("→ vienodų laipsnių!", "→ matching exponents!"), 66, CYEL).next_to(i1, DOWN, buff=0.2)
        fitw(i1); fitw(i2)
        self.write(i1, rt=0.8); self.write(i2, rt=0.8)

        self.seg("multiply")
        self.play(FadeOut(VGroup(i1, i2)), run_time=0.3)
        times = ctex(r"\times", color=CYEL).next_to(e2, LEFT, buff=0.35)
        self.content.add(times)
        self.write(times, rt=0.4)
        for i, c in [(0, CBLU), (1, CPNK), (2, CYEL)]:
            e1[i].set_color(c)
        e2[0].set_color(CBLU); e2[1].set_color(CPNK)
        self.add_sound(A("pop.wav"))
        self.play(Indicate(VGroup(e1[0:3], e2[0:2]), color=None, scale_factor=1.06), run_time=0.6)
        tbl = VGroup(ctex("a:", r"\ 2+2=4", size=72, color=CBLU), ctex("b:", r"\ 3+1=4", size=72, color=CPNK),
                     ctex("c:", r"\ 4=4", size=72, color=CYEL)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        tbl.move_to(DOWN * 0.9).set_x(-1.2)
        for row in tbl:
            self.write(row, rt=0.6)
        allfour = hand(T("visi po 4!", "all fours!"), 76, CYEL).next_to(tbl, RIGHT, buff=0.5)
        if allfour.get_right()[0] > 4.0:
            allfour.next_to(tbl, DOWN, buff=0.25).align_to(tbl, LEFT)
        self.write(allfour, rt=0.5)

        self.seg("rule")
        self.play(FadeOut(VGroup(tbl, allfour)), run_time=0.3)
        card = self.rule_card(T("TAISYKLĖ", "THE RULE"),
                              [MathTex(r"a^m\cdot a^n=a^{m+n}", font_size=96, color=DARK),
                               MathTex(r"a^n b^n c^n=(abc)^n", font_size=80, color=DARK)],
                              "FORMULYNE NĖRA!", "MEMORISE THIS!")

        self.seg("result")
        self.card_out(card)
        line = Line(ORIGIN, RIGHT, color=CHALK, stroke_width=6)
        line.put_start_and_end_on(np.array([times.get_left()[0], e2.get_bottom()[1] - 0.25, 0]),
                                  np.array([e1.get_right()[0] + 0.2, e2.get_bottom()[1] - 0.25, 0]))
        self.content.add(line)
        self.chalk_snd(0.6); self.play(Create(line), run_time=0.4)
        e3 = ctex("a^4", "b^4", "c^4", "=", "5^{16}")
        self.step(e3, gap=0.35, x=e1.get_left()[0], rt=0.9)
        e4 = ctex("(abc)^4", "=", "5^{16}")
        self.step(e4, gap=0.45, x=e1.get_left()[0], rt=0.9)

        self.seg("finish")
        e5 = ctex("abc", "=", "5^4", "=", "625", size=98)
        self.step(e5, gap=0.5, x=e1.get_left()[0], rt=1.2)
        box = self.boxed(e5[4]); self.content.add(box)

        y = e5.get_bottom()[1] - 1.0
        if y < board.BOTTOM + 0.3:
            self.scroll_if_needed(y - 0.6)
            y = e5.get_bottom()[1] - 1.0
        self.outro(y)


# =====================================================================
class V2(VoiceBoard):
    VID = "v2"

    def construct(self):
        self.seg("hook")
        q = ctex(r"10\cdot 9\cdot 8=720", size=120).move_to(UP * 2.4)
        self.write(q, rt=1.0)
        qq = hand("?", 160, CYEL).next_to(q, RIGHT, buff=0.15)
        self.write(qq, rt=0.3)
        cross = VGroup(Line(q.get_corner(UL), q.get_corner(DR)), Line(q.get_corner(DL), q.get_corner(UR))).set_stroke(RED, 10)
        self.chalk_snd(0.6); self.play(Create(cross), run_time=0.5)
        h2 = fitw(hand(T("Beveik visi čia suklysta", "Almost everyone gets this wrong"), 84, CYEL)).next_to(q, DOWN, buff=0.7)
        self.write(h2, rt=0.9)

        self.seg("problem")
        self.add_sound(A("whoosh.wav"))
        self.play(FadeOut(VGroup(q, qq, cross, h2), shift=UP), run_time=0.4)
        title = fitw(hand(T("Kiek kodų?", "How many numbers?"), 110, CYEL)).move_to(UP * 5.2)
        p1 = fitw(hand(T("nuo 100 iki 999,", "from 100 to 999"), 76, CHALK)).next_to(title, DOWN, buff=0.4)
        p2 = fitw(hand(T("visi 3 skaitmenys skirtingi", "with 3 different digits"), 76, CHALK)).next_to(p1, DOWN, buff=0.2)
        self.write(title, rt=0.7); self.write(p1, rt=0.7); self.write(p2, rt=0.9)

        self.countdown(y=0.2)

        self.seg("why_not")
        n1 = ctex(r"10\cdot 9\cdot 8", "=720", size=90).move_to(UP * 1.3)
        self.write(n1, rt=0.8)
        n2 = hand(T("įskaičiuoja ir „012“!", "that counts “012” too!"), 72, CPNK).next_to(n1, DOWN, buff=0.35)
        fitw(n2); self.write(n2, rt=0.8)
        cr = VGroup(Line(n1.get_corner(UL), n1.get_corner(DR)), Line(n1.get_corner(DL), n1.get_corner(UR))).set_stroke(RED, 8)
        self.chalk_snd(0.6); self.play(Create(cr), run_time=0.5)
        n3 = fitw(hand(T("kodas neprasideda nuliu", "can't start with 0"), 70, CYEL)).next_to(n2, DOWN, buff=0.3)
        self.write(n3, rt=0.8)

        # langeliai
        self.play(FadeOut(VGroup(n1, n2, cr, n3)), run_time=0.4)
        boxes = VGroup(*[Square(side_length=1.9, color=CHALK, stroke_width=6) for _ in range(3)]).arrange(RIGHT, buff=0.55)
        boxes.move_to(UP * 0.9)
        self.chalk_snd(1.0)
        self.play(LaggedStart(*[Create(b) for b in boxes], lag_ratio=0.25), run_time=0.9)
        vals = ["9", "9", "8"]
        notes = [T("1–9", "1–9"), T("be 1-ojo", "not the 1st"), T("be 2 panaud.", "not 2 used")]
        cols = [CBLU, CPNK, GRN]
        nums = VGroup()
        for i, key in enumerate(["slot1", "slot2", "slot3"]):
            self.seg(key)
            nv = hand(vals[i], 150, cols[i]).move_to(boxes[i])
            nt = fitw(hand(notes[i], 52, cols[i]), 1.95).next_to(boxes[i], DOWN, buff=0.2)
            self.write(nv, nt, rt=0.8)
            nums.add(VGroup(nv, nt))
        dots = VGroup(*[ctex(r"\cdot", size=120).move_to((boxes[j].get_right() + boxes[j + 1].get_left()) / 2) for j in range(2)])
        self.write(dots, rt=0.4)

        self.seg("rule")
        card = self.rule_card(T("DAUGYBOS TAISYKLĖ", "THE COUNTING RULE"),
                              [fitw(Text(T("renkamės paeiliui → dauginam", "choices in a row → multiply"),
                                         font=HAND, font_size=72, color=DARK, weight=BOLD), 6.6),
                               MathTex(r"n_1\cdot n_2\cdot n_3", font_size=96, color=DARK)],
                              "FORMULYNE NĖRA!", "MEMORISE THIS!", y=-1.6)

        self.seg("finish")
        self.card_out(card)
        ans = ctex(r"9\cdot 9\cdot 8=", "648", size=110).move_to(DOWN * 2.0)
        self.write(ans, rt=1.0)
        self.boxed(ans[1])
        self.outro(-3.3)


# =====================================================================
class V3(VoiceBoard):
    VID = "v3"

    def cylinder(self, c, w=2.6, h=3.0):
        top = Ellipse(width=w, height=0.7, color=CBLU, stroke_width=6).move_to(c + UP * h / 2)
        bot = Arc(radius=1, start_angle=PI, angle=PI, color=CBLU, stroke_width=6).stretch(w / 2, 0).stretch(0.35, 1)
        bot.move_to(c + DOWN * h / 2 + DOWN * 0.175)
        bot_back = DashedVMobject(Arc(radius=1, start_angle=0, angle=PI, color=CBLU, stroke_width=4).stretch(w / 2, 0).stretch(0.35, 1)
                                  .move_to(c + DOWN * h / 2 + UP * 0.175), num_dashes=10)
        l = Line(top.get_left(), top.get_left() + DOWN * h, color=CBLU, stroke_width=6)
        r = Line(top.get_right(), top.get_right() + DOWN * h, color=CBLU, stroke_width=6)
        side = Polygon(top.get_left(), top.get_right(), top.get_right() + DOWN * h, top.get_left() + DOWN * h,
                       stroke_width=0, fill_color=CBLU, fill_opacity=0.18)
        return VGroup(side, l, r, bot, bot_back, top)

    def construct(self):
        self.seg("hook")
        h1 = fitw(hand(T("Bijai geometrijos?", "Scared of geometry?"), 120)).move_to(UP * 2.4)
        self.write(h1, rt=0.8); self.wait(0.4)
        h2 = fitw(hand(T("Vienas triukas:", "One trick:"), 84, CBLU)).next_to(h1, DOWN, buff=0.5)
        self.write(h2, rt=0.6)
        h3 = fitw(hand(T("išvyniok!", "unroll it!"), 120, CYEL)).next_to(h2, DOWN, buff=0.3)
        self.write(h3, rt=0.7)

        self.seg("problem")
        self.add_sound(A("whoosh.wav"))
        self.play(FadeOut(VGroup(h1, h2, h3), shift=UP), run_time=0.4)
        title = fitw(hand(T("Rask pagrindo plotą", "Find the base area"), 100, CYEL)).move_to(UP * 5.3)
        p1 = fitw(hand(T("šonas išvyniotas – kvadratas,", "the side unrolls into a square"), 66, CHALK)).next_to(title, DOWN, buff=0.35)
        p2 = VGroup(hand(T("jo plotas", "with area"), 66, CHALK), ctex(r"36\pi^2", size=80)).arrange(RIGHT, buff=0.25).next_to(p1, DOWN, buff=0.2)
        self.write(title, rt=0.8); self.write(p1, rt=0.8); self.write(p2, rt=0.8)
        c0 = DOWN * 0.4
        cyl = self.cylinder(c0)
        self.chalk_snd(1.0); self.play(Create(cyl), run_time=1.0)

        self.countdown(y=-3.0)

        self.seg("unroll")
        side, l, r, bot, bot_back, top = cyl
        rect = Rectangle(width=4.6, height=3.0, color=CBLU, stroke_width=6, fill_color=CBLU, fill_opacity=0.18).move_to(c0)
        self.add_sound(A("whoosh.wav"))
        self.play(FadeOut(VGroup(top, bot, bot_back)), ReplacementTransform(VGroup(side, l, r), rect), run_time=1.4)
        lh = hand("h", 80, CHALK).next_to(rect, LEFT, buff=0.2)
        lw = ctex(r"2\pi r", size=80, color=CYEL).next_to(rect, DOWN, buff=0.2)
        nw = fitw(hand(T("(apskritimo ilgis)", "(circumference)"), 54, CYEL)).next_to(lw, DOWN, buff=0.1)
        self.write(lh, rt=0.4); self.write(lw, nw, rt=0.8)

        self.seg("square")
        sq = Square(side_length=3.0, color=CBLU, stroke_width=6, fill_color=CBLU, fill_opacity=0.18).move_to(c0)
        self.play(Transform(rect, sq), lh.animate.next_to(sq, LEFT, buff=0.2),
                  VGroup(lw, nw).animate.next_to(sq, DOWN, buff=0.2), run_time=0.8)
        inside = ctex(r"36\pi^2", size=72).move_to(sq)
        self.write(inside, rt=0.5)
        sidev = ctex(r"a=\sqrt{36\pi^2}=6\pi", size=80, color=CHALK).next_to(nw, DOWN, buff=0.35)
        self.write(sidev, rt=1.0)

        self.seg("radius")
        rr = ctex(r"2\pi r=6\pi\ \Rightarrow\ r=3", size=84, color=CYEL).next_to(sidev, DOWN, buff=0.3)
        fitw(rr); self.write(rr, rt=1.0)

        self.seg("rule")
        card = self.rule_card(T("CILINDRAS", "CYLINDER"),
                              [MathTex(r"S_{\text{" + T("šon", "side") + r"}}=2\pi R\cdot H", font_size=92, color=DARK),
                               fitw(Text(T("išklotinė – stačiakampis 2πR × H", "unrolled: a 2πR × H rectangle"),
                                         font=HAND, font_size=66, color=DARK, weight=BOLD), 6.6)],
                              "FORMULYNE YRA ✓", "REMEMBER THIS!", good=True, y=-0.4)

        self.seg("finish")
        self.card_out(card)
        self.play(FadeOut(VGroup(rect, lh, lw, nw, inside, sidev, p1, p2)), rr.animate.move_to(UP * 4.0), run_time=0.6)
        disk = Circle(radius=1.3, color=CPNK, stroke_width=6, fill_color=CPNK, fill_opacity=0.3).move_to(UP * 1.9)
        rad = Line(disk.get_center(), disk.get_center() + RIGHT * 1.3, color=CHALK, stroke_width=5)
        rl = hand("3", 64).next_to(rad, UP, buff=0.05)
        self.chalk_snd(0.8); self.play(Create(disk), Create(rad), FadeIn(rl), run_time=0.8)
        ans = ctex(r"S=\pi r^2=", r"9\pi", size=104).move_to(DOWN * 0.5)
        self.write(ans, rt=1.0)
        self.boxed(ans[1])
        warn = fitw(hand(T("pagrindo, ne šono!", "the base, not the side!"), 64, CPNK)).next_to(ans, DOWN, buff=0.3)
        self.write(warn, rt=0.6)
        self.outro(warn.get_bottom()[1] - 0.6)
