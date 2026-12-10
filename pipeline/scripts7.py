"""Nauji EN formatai (testas iki sekmadienio): A IQ testas, B istorija, C ginčas, D pabėgimas, E triukas.
Segmentas: key, en, (lt), voice (nebūtina; numatytas pagal video)."""

VIDEOS = {
    # A — IQ testas, 3 lygiai
    "x1": [
        dict(key="hook", en="Only one percent pass level three."),
        dict(key="q1", en="Level one. What comes next? Two, six, twelve, twenty."),
        dict(key="a1", en="Thirty. The gaps grow by two."),
        dict(key="q2", en="Level two. Three cats catch three mice in three minutes. How many cats catch a hundred mice in a hundred minutes?"),
        dict(key="a2", en="Still three. Each cat catches one mouse every three minutes."),
        dict(key="q3", en="Level three. A bat and a ball cost one dollar ten. The bat costs one dollar more than the ball. How much is the ball?"),
        dict(key="a3", en="Five cents, not ten. Ten cents would make the total one twenty."),
        dict(key="outro", en="One, two or three? Comment your score."),
    ],
    # B — istorija su žmogeliukais: dingęs doleris
    "x2": [
        dict(key="s1", en="Three friends rent a hotel room for thirty dollars. Each pays ten."),
        dict(key="s2", en="Then the manager says the room costs only twenty five, and sends five dollars back with the bellboy."),
        dict(key="s3", en="Five won't split three ways. So the bellboy keeps two, and gives each friend one dollar."),
        dict(key="s4", en="Now each friend paid nine. Three times nine is twenty seven. Plus the bellboy's two is twenty nine. Where is the missing dollar?"),
        dict(key="s5", en="There is no missing dollar. The twenty seven already includes the bellboy's two."),
        dict(key="s6", en="Twenty five for the room, plus two for the bellboy, is twenty seven. Plus the three they got back, thirty."),
        dict(key="outro", en="Did it fool you? Tell me below."),
    ],
    # C — ginčas: 8 ÷ 2(2+2)
    "x3": [
        dict(key="s1", en="Eight divided by two, times two plus two. Two friends, two answers.", voice="af_bella"),
        dict(key="max", en="It's one! Two times four first, and eight divided by eight is one.", voice="am_michael"),
        dict(key="mia", en="No way. It's sixteen! After the brackets you go left to right.", voice="af_heart"),
        dict(key="pick", en="Pick a side before the answer.", voice="af_bella"),
        dict(key="s2", en="Brackets first, two plus two is four. Division and multiplication have the same rank, so left to right. Eight divided by two is four, times four is sixteen.", voice="af_bella"),
        dict(key="s3", en="Max uses an older habit where the two sticks to the bracket. That's why good math is written clearly.", voice="af_bella"),
        dict(key="outro", en="Team one or team sixteen? Comment below.", voice="af_bella"),
    ],
    # D — pabėk iš kambario
    "x4": [
        dict(key="s1", en="You're locked in. The door needs a three digit code. Three clues."),
        dict(key="c1", en="Clue one. The digits add up to ten."),
        dict(key="c2", en="Clue two. The first digit is twice the last."),
        dict(key="c3", en="Clue three. The middle digit is the biggest, and all digits are different."),
        dict(key="go", en="Five seconds. Go."),
        dict(key="s2", en="Try the last digit. If it's one, the first is two, and the middle must be seven. Two, seven, one."),
        dict(key="s3", en="If it's two, the first is four and the middle is four too. Not allowed. Three or more fails as well."),
        dict(key="outro", en="Code two seven one. Did you escape? Comment your time."),
    ],
    # E — triukas: ×11
    "x5": [
        dict(key="s1", en="Multiply any two digit number by eleven in one second."),
        dict(key="s2", en="Fifty three. Add the digits, eight, and put it in the middle. Five hundred eighty three."),
        dict(key="s3", en="Seventy eight. Seven plus eight is fifteen. Write the five, carry the one. Eight hundred fifty eight."),
        dict(key="s4", en="Your turn. Sixty four times eleven."),
        dict(key="s5", en="Seven hundred four. Did you carry the one?"),
        dict(key="outro", en="Comment a number, I'll check it."),
    ],
}
