"""Balta lenta + ranka su markeriu, kuri seka rašymą. Bendras visų naujų video šablonas."""
import json, os
SLOW = float(os.environ.get("WB_SLOW", "1.25"))      # rašymas lėtesnis
GAP = float(os.environ.get("WB_GAP", "0.3"))         # pauzė po balso segmento, s
PADX = float(os.environ.get("WB_PADX", "1.5"))       # pauzės be balso
END_HOLD = float(os.environ.get("WB_END", "2.5"))    # laikymas pabaigoje, s
from manim import *

LANG = os.environ.get("VLANG", "lt")
HERE = os.path.dirname(os.path.abspath(__file__))
A = lambda f: os.path.join(HERE, "assets", f)

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.frame_rate = 30

INK = "#1B2A4A"
RED = "#D7263D"
BLUE = "#1F6FEB"
GREEN = "#1E8E55"
ORANGE = "#E36414"
GREY = "#8A93A6"
DARK = "#262626"
TITLE_FONT = "Permanent Marker"
HAND_FONT = "Caveat"
SANS = "Fira Sans"
BOTTOM = -3.4
LEFT_X = -3.7
HAND_REST = np.array([3.2, -5.6, 0])
HAND_AWAY = np.array([7.5, -10.0, 0])


def T(lt, en):
    return lt if LANG == "lt" else en


def fitw(m, w=8.0):
    return m.scale_to_fit_width(min(m.width, w))


def title(s, size=96, color=INK):
    return Text(s, font=TITLE_FONT, font_size=size, color=color)


def hand(s, size=72, color=INK, weight=BOLD):
    return Text(s, font=HAND_FONT, font_size=size, color=color, weight=weight, line_spacing=0.8)


def mtex(*s, size=96, color=INK):
    return MathTex(*s, font_size=size, color=color)


def marker_box(m, buff=0.2, color=RED):
    np.random.seed(int(m.get_center()[0] * 100) % 1000)
    r = m.get_corner(UR) + np.array([buff, buff * 0.8, 0])
    l = m.get_corner(DL) - np.array([buff, buff * 0.8, 0])
    j = lambda: np.random.uniform(-0.05, 0.05, 3) * np.array([1, 1, 0])
    pts = [np.array([l[0], r[1], 0]) + j(), r + j(), np.array([r[0], l[1], 0]) + j(), l + j(),
           np.array([l[0] + 0.15, r[1] + 0.03, 0])]
    return VMobject(color=color, stroke_width=7).set_points_as_corners(pts)


def cross_out(m, color=RED):
    return VGroup(Line(m.get_corner(UL), m.get_corner(DR)), Line(m.get_corner(DL), m.get_corner(UR))).set_stroke(color, 9)


class WhiteBoard(Scene):
    VID = ""
    SCRIPTS = None

    def setup(self):
        self.add(ImageMobject(A(getattr(self, "BG", "whiteboard.png"))).set(height=16))
        tool = os.environ.get("WB_TOOL", "marker")   # "marker" arba "hand"
        name, hgt = ("marker_pen", 3.0) if tool == "marker" else ("hand_arm", 3.8)
        meta = json.load(open(A(f"hand/{name}.json")))
        self.hand_img = ImageMobject(A(f"hand/{name}.png")).set(height=hgt)
        w, h = self.hand_img.width, self.hand_img.height
        tx, ty = meta["tip"]
        self.tip_off = np.array([(tx / meta["w"] - 0.5) * w, (0.5 - ty / meta["h"]) * h, 0])
        self.hand_img.set_z_index(100)
        self.place_hand(HAND_AWAY)
        self.add(self.hand_img)
        self.segs = {s["key"]: s for s in self.SCRIPTS[self.VID]}
        path = os.path.join(HERE, f"timings4_{self.VID}_{LANG}.json")
        self.real = json.load(open(path)) if os.path.exists(path) else None
        self.marks, self._cur = {}, None

    # ---------- ranka ----------
    def place_hand(self, p):
        self.hand_img.move_to(np.array(p) - self.tip_off)

    def hand_to(self, p, rt=0.25):
        self.play(self.hand_img.animate.move_to(np.array(p) - self.tip_off), run_time=rt, rate_func=smooth)

    def hand_rest(self, rt=0.35):
        self.hand_to(HAND_REST, rt)

    def hand_away(self, rt=0.35):
        self.hand_to(HAND_AWAY, rt)

    def _paths(self, mobs):
        out = []
        for m in mobs:
            for sm in m.family_members_with_points():
                if isinstance(sm, VMobject) and sm.get_num_points() > 1:
                    out.append(sm)
        return out

    def _follow(self, mobs, tracker):
        paths = self._paths(mobs)
        if not paths:
            return None
        lens = np.array([max(np.linalg.norm(sm.get_end() - sm.get_start()) + sm.width + sm.height, 0.05) for sm in paths])
        cum = np.concatenate([[0], np.cumsum(lens)]) / lens.sum()

        def upd(h):
            a = min(max(tracker.get_value(), 0), 0.9999)
            i = int(np.searchsorted(cum, a, side="right") - 1)
            i = min(i, len(paths) - 1)
            frac = (a - cum[i]) / max(cum[i + 1] - cum[i], 1e-6)
            try:
                p = paths[i].point_from_proportion(min(max(frac, 0), 1))
            except Exception:
                p = paths[i].get_center()
            h.move_to(p - self.tip_off)
        return paths, upd

    def _sound(self, rt):
        d = min([0.4, 0.6, 0.8, 1.0, 1.2, 1.5, 2.0], key=lambda x: abs(x - rt))
        # rašymo garsas labai tylus (vartotojo prašymu); WB_WRITE_GAIN dB, numatyta -18
        if os.environ.get("WB_WRITE_SFX", "1") == "1":  # rašymo garsas: 1 įjungtas (labai tylus), 0 išjungtas
            self.add_sound(A(f"marker_{d}.wav"), gain=float(os.environ.get("WB_WRITE_GAIN", "-18")))

    def write(self, *mobs, rt=1.0, anim=Write):
        rt = rt * SLOW
        t = ValueTracker(0)
        f = self._follow(mobs, t)
        if f is None:
            self.play(*[anim(m) for m in mobs], run_time=rt)
            return
        paths, upd = f
        self.hand_to(paths[0].point_from_proportion(0), rt=0.18)
        self.hand_img.add_updater(upd)
        self._sound(rt)
        self.play(*[anim(m) for m in mobs], t.animate.set_value(1), run_time=rt, rate_func=linear)
        self.hand_img.remove_updater(upd)

    def draw(self, *mobs, rt=0.8):
        self.write(*mobs, rt=rt, anim=Create)

    # ---------- segmentai (balsui) ----------
    def seg(self, key):
        if self._cur:
            el = self.renderer.time - self._t0
            need = (self.real[self._cur] + GAP) if self.real else 0
            if self.real:
                rem = max(need - el, 0)
            elif os.environ.get("WB_EST", "1") == "1":
                # peržiūra be balso: laikas pagal numatomą balso trukmę (~12,5 simb./s)
                rem = len(self.segs[self._cur][LANG]) / 12.5 + GAP - el
            else:
                rem = self.segs[self._cur]["pad"] * PADX
            if rem > 0.04:
                self.wait(rem)
        self._cur = key
        if key:
            self._t0 = self.renderer.time
            self.marks[key] = round(self.renderer.time, 3)

    def finish_marks(self):
        self.seg(None)
        self.wait(0.3)
        json.dump(self.marks, open(os.path.join(HERE, f"marks4_{self.VID}_{LANG}.json"), "w"), indent=1)

    # ---------- bendros dalys ----------
    def countdown(self, y=-1.4, lt="Pabandyk pats…", en="Try it yourself…"):
        self.seg("try")
        self.hand_rest(0.3)
        th = fitw(hand(T(lt, en), 76, BLUE)).move_to(UP * y)
        self.play(FadeIn(th), run_time=0.25)
        tick = float(os.environ.get("WB_TICK", "1.0"))
        for k in (3, 2, 1):
            n = title(str(k), 120, ORANGE).next_to(th, DOWN, buff=0.25)
            self.add_sound(A("wb_tick.wav"))
            self.play(FadeIn(n, scale=0.6), run_time=0.25)
            self.wait(tick - 0.5)
            self.play(FadeOut(n), run_time=0.25)
        self.play(FadeOut(th), run_time=0.2)

    def rule_card(self, head, lines, stamp_lt, stamp_en, stamp_color=RED, y=-0.6, hold=2.0):
        self.hand_away(0.3)
        note = RoundedRectangle(width=7.6, height=1.6 + 1.15 * len(lines), corner_radius=0.1,
                                fill_color="#FFE45C", fill_opacity=1, stroke_width=0)
        shadow = note.copy().set_fill("#000000", 0.12).shift(DOWN * 0.08 + RIGHT * 0.08)
        nt = Text(head, font=SANS, font_size=44, color=DARK, weight=BOLD)
        body = VGroup(nt, *lines).arrange(DOWN, buff=0.3)
        fitw(body, 7.0)
        card = VGroup(shadow, note, body.move_to(note)).rotate(-2.5 * DEGREES).move_to(UP * y)
        card.set_z_index(50)
        self.add_sound(A("wb_whoosh.wav"))
        self.play(FadeIn(card, shift=LEFT * 6), run_time=0.5)
        self.wait(hold)
        st = Text(T(stamp_lt, stamp_en), font=SANS, font_size=42, color=stamp_color, weight=BOLD)
        stamp = VGroup(SurroundingRectangle(st, color=stamp_color, buff=0.18, stroke_width=6), st)
        stamp.rotate(9 * DEGREES).move_to(card.get_bottom() + UP * 0.05 + RIGHT * 1.3).set_z_index(51)
        if stamp.get_right()[0] > 4.1:
            stamp.shift(LEFT * (stamp.get_right()[0] - 4.1))
        self.add_sound(A("wb_pop.wav"))
        self.play(FadeIn(stamp, scale=1.8), run_time=0.3)
        self.wait(1.2)
        return VGroup(card, stamp)

    def card_out(self, card):
        self.add_sound(A("wb_whoosh.wav"))
        self.play(FadeOut(card, shift=RIGHT * 6), run_time=0.45)

    def boxed(self, m, color=RED):
        box = marker_box(m, buff=0.2, color=color)
        self.draw(box, rt=0.6)
        self.add_sound(A("wb_ding.wav"))
        self.play(Indicate(VGroup(m, box), color=None, scale_factor=1.1), run_time=0.7)
        return box

    def outro(self, y, lt="Kiek gavai? Rašyk komentaruose ↓", en="What did you get? Comment below ↓"):
        self.seg("outro")
        end = fitw(hand(T(lt, en), 74, BLUE)).move_to(UP * y)
        self.write(end, rt=1.0)
        self.hand_away(0.6)  # markeris išeina iš kadro, kad neuždengtų teksto
        self.finish_marks()
        self.wait(END_HOLD)  # nenukerpam iškart po rodyklės
