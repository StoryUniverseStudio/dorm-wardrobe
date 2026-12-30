"""Where every piece of the wardrobe goes. Imported by build.py. Sizes are in metres. The wardrobe stands on Z = 0, and its front faces -Y."""
import json, math, os
import live
from live import Live, choose, derive, frame, least, most, number, when_less, whole
NAME = 'Dorm wardrobe'; START = json.loads(os.environ.get('WARDROBE', '{}'))   # other starting settings, for the ready-made files
def control(name, letter, value, *a, **k): return live.control(name, letter, START.get(name, value), *a, **k)
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); BACK, FRONT, DOWN = (-1, 0, 0), (0, -1, 0), (0, 0, -1); FULL_TURN = math.radians(270)
WOODS = ('Light oak', 'Honey oak', 'Brown oak'); WOOD, END = WOODS[0], WOODS[0] + ' end grain'
WIDE = control('Width', 'W', .914, .50, 1.22, tip='36 inches with two doors, or 24 with one'); DEEP = control('Depth', 'D', .610, .50, .75); HIGH = control('Height', 'H', 1.829, 1.50, 2.20)
DOORS = control('Doors', 'B', 2, 0, 2, 'NONE', '0 is an open front. One door is hinged on the left'); SWING = [control(f'{n} door open', f'Q{i + 1}', 0., 0., FULL_TURN, 'ANGLE', 'Folds back against the side') for i, n in enumerate(('Left', 'Right'))]; HANDLES = control('Door handles', 'G', 0, 0, 1, 'NONE', '0 has wire pulls, 1 has wooden knobs')
COUNT = control('Drawers', 'N', 2, 0, 3, 'NONE', 'Under the doors'); OPENS = [control(f'Drawer {i + 1} open', f'O{i + 1}', 0., 0., .70, tip='Counted from the top') for i in range(3)]
STYLE = control('Drawer fronts', 'F', 0, 0, 4, 'NONE', '0 has a finger groove along the whole top edge, 1 has grooves top and bottom that stop short of the ends, 2 has a scoop, 3 has wire pulls and 4 has wooden knobs'); SLIDES = control('Slides', 'S', 0, 0, 1, 'NONE', '0 has ball bearings and opens all the way, 1 has rollers and opens most of the way')
SHELF = control('Hat shelf', 'K', 1, 0, 1, 'NONE', 'Above the clothes rod'); HOOKS = control('Towel hooks', 'J', 1, 0, 1, 'NONE', 'Inside the left door')
OAK = control('Wood colour', 'C', 0, 0, 2, 'NONE', '0 light, 1 honey, 2 brown'); WEAR = control('Wear', 'A', .35, 0., 1., 'FACTOR', 'Knocks and rubbed edges')
STEEL, PLASTIC, PULL, ZINC = 'White powder coat', 'Black textured powder coat', 'Black powder coat', 'Zinc-plated steel'
MATERIALS = {'wood-oak-varnished/Varnished oak': [w + e for w in WOODS for e in ('', ' end grain')], 'powder-coat/Powder coat': [STEEL, PLASTIC, PULL], 'zinc-plated-steel/Zinc-plated steel': [ZINC]}
GROUPS = {'sawn-board/Sawn board': ['Sawn board'], 'drawer/Drawer': ['Drawer'], 'ball-slide/Ball slide': ['Ball slide'], 'drawer-slide/Drawer slide': ['Drawer slide'], 'cabinet-hinge/Cabinet hinge': ['Cabinet hinge'], 'magnetic-catch/Magnetic catch': ['Magnetic catch'], 'metal-fastener/Metal fastener': ['Metal fastener'], 'metal-bar/Metal bar': ['Metal bar'], 'turned-part/Turned part': ['Turned part']}
OUTLINES = {'turned-part/Turned part': ['Drawer knob']}   # curves that a piece is turned from
TOP, PANEL, FRONTS, RAIL = .0205, .0205, .019, .019   # thicknesses of the top, the sides, the doors and drawer fronts, and the rails
FOOT, OVER, LOW, GAP, UNIT = .008, .010, .085, .004, .200   # the feet, how far the top sticks out, the bottom of the lowest drawer, the gaps around the fronts, and the height of a drawer
PIN, EDGE, STAND = .0042, .0021, .0272         # the hinge: from its pin forward to the face of the door, sideways to the door's edge, and back to the front of the side panel
OUTER = derive('OX', WIDE / 2 - OVER); FACE0 = derive('DF', .012 - DEEP / 2); PINY = derive('PY', FACE0 - PIN); FACE = derive('FY', PINY + STAND); REAR = derive('RY', DEEP / 2 - OVER); DOORBACK = derive('DB', FACE0 + FRONTS)   # the outside of the sides, the face of the doors and drawers, the pins, the front and back of the sides, and the back of the doors
UNDER = derive('UZ', HIGH - TOP); FLOOR = derive('FZ', LOW + COUNT * UNIT); HOLE = derive('HW', (OUTER - PANEL) * 2)
SPAN = derive('SP', OUTER * 2 - (EDGE + .002) * 2); LEAF = derive('LW', when_less(DOORS, 2, SPAN, SPAN / 2 - .0015)); TALL = derive('TL', UNDER - FLOOR - GAP)   # the whole front, one door's width, and a door's height
LIMIT = derive('LM', FULL_TURN - .042 / (LEAF - .05)); TURN = [derive(f'T{i + 1}', least(a, LIMIT)) for i, a in enumerate(SWING)]   # the handle touches the side before the door is quite flat
LONG = derive('DL', REAR - FACE0 - .042); RUN = derive('RL', LONG - .040); REACH = derive('RC', when_less(SLIDES, 1, RUN - .010, RUN - .100))   # how deep each drawer is, the length of the slides, and how far a drawer opens
HATS = derive('HZ', UNDER - .300); ROD = derive('RZ', when_less(SHELF, 1, UNDER - .100, HATS - .085))
LEFT_PIN, RIGHT_PIN = derive('PL', .002 - OUTER), derive('PR', OUTER - .002)
MOVING = [('left door pivot', frame(X, Y, (LEFT_PIN, PINY, 0.)), 'rotation_euler', 2, -TURN[0]), ('right door pivot', frame(X, Y, (RIGHT_PIN, PINY, 0.)), 'rotation_euler', 2, TURN[1])]
is_style = lambda n, yes, no=0.: when_less(abs(STYLE - n), .5, yes, no)
FINISH = {'Wood': OAK}


def board(name, length, width, thick, x, y, at, seed, **k):   # `at` is the middle of its near end
    return dict(name=name, group='Sawn board', set=dict(dict(Length_1=length, Width=width, Thickness=thick, Seed=seed, Edge_radius=.0025, Edge_wear=WEAR * .4, Knocks=WEAR * .5, Point_spacing=2.), **k), mat={'Wood': WOOD, 'End grain': END}, at=frame(x, y, at))
def metal(name, group, x, y, at, seed, mat, **k): return dict(name=name, group=group, set=dict(k, Seed=seed, Edge_wear=WEAR), mat={'Metal': mat}, at=frame(x, y, at))


def pull_at(name, x, y, at, seed, **k): return dict(metal(name, 'Metal bar', x, y, at, seed, PULL, Shape='Bow', Length=.096, Height=.030, Corner_radius=.010, Bar_width=.008, Section='Round', Unevenness=0., Hammer_marks=0., Pitting=0.), **k)
def knob_at(name, at, seed, **k): return dict(name=name, group='Turned part', set=dict(Outline='Drawer knob', Width=.038, Unevenness=0., Out_of_round=0., Turning_marks=.05, Knocks=WEAR * .3, Edge_wear=WEAR * .5, Dirt=WEAR * .4, Seed=seed), mat={'Sides': WOOD, 'Ends': END}, at=frame(X, Z, at), **k)
def disc(name, x, y, at, seed, size, high, mat, **k): return dict(metal(name, 'Metal fastener', x, y, at, seed, mat, Length=.012, Shaft_width=.004, Shaft_shape='Round', Taper=0., End_1='Flat', Size_1=size, Height_1=high, End_2='None', Unevenness=0., Hammer_marks=0., Pitting=0.), **k)


def door(side, s, on, seed):   # everything that swings with one door, and the fixed half of its hinges. s is -1 on the left and 1 on the right
    pin = LEFT_PIN if s < 0 else RIGHT_PIN; x = lambda v: pin - (v + EDGE) * s; group = f'{side} door pivot'; mid = FLOOR + TALL / 2; out = [dict(board(f'{side} door', TALL, LEAF, FRONTS, Z, X, (x(LEAF / 2), FACE0 + FRONTS / 2, FLOOR), seed, Strips=3, Point_spacing=3.), on=group, show=on)]
    for k, z in ((1, UNDER - .130), (2, mid), (3, FLOOR + .130)):
        for part, word in (('Cabinet leaf', 'cabinet'), ('Door leaf', 'door')): out.append(dict(name=f'{side} hinge {k}, {word}', group='Cabinet hinge', set=dict(Part=part, Door_thickness=FRONTS, Panel_thickness=PANEL, Right=s > 0, Seed=seed + k, Edge_wear=WEAR), mat={'Metal': ZINC}, at=frame(X, Y, (pin, PINY, z)), show=on, **({'on': group} if word == 'door' else {})))
    grip = x(LEAF - .050); up = most(1.02, FLOOR + .25); out.append(pull_at(f'{side} door pull', Z, X, (grip, FACE0, up), seed + 5, on=group, show=on * (1 - HANDLES))); out.append(knob_at(f'{side} door knob', (grip, FACE0, up), seed + 6, on=group, show=on * HANDLES))
    catch = dict(Seed=seed + 7, Edge_wear=WEAR); there = frame(X, Y, (x(LEAF - .060), DOORBACK + .00145, UNDER - RAIL)); mat = {'Case': STEEL, 'Metal': ZINC}; out.append(dict(name=f'{side} catch, magnet', group='Magnetic catch', set=dict(catch, Part='Magnet'), mat=mat, at=there, show=on)); out.append(dict(name=f'{side} catch, plate', group='Magnetic catch', set=dict(catch, Part='Plate'), mat=mat, at=there, on=group, show=on))
    return out


def drawer(name, z, high, pull, seed, on):   # a drawer, both kinds of slide, and every kind of handle. Only the chosen ones show
    low = z + .012; ball, roller = on * (1 - SLIDES), on * SLIDES; y = FACE + .002
    out = [dict(name=name, group='Drawer', set=dict(Width=SPAN, Height=high, Depth=LONG, Front_thickness=FRONTS, Side_gap=(SPAN - HOLE) / 2 + .0135, Bottom_gap=.012, Top_gap=.025, Finger_bevel=is_style(0, .012), Groove_depth=is_style(1, .012), Finger_scoop=is_style(2, .024), Scoop_width=.150, Seed=seed, Edge_wear=WEAR * .5), mat={'Front': WOOD, 'Front end grain': END, 'Box': WOOD, 'Box end grain': END, 'Bottom': WOOD}, at=frame(X, Y, (0, FACE0 - pull, z)), show=on)]
    for s, side in ((-1, 'left'), (1, 'right')):
        for part, move in (('Cabinet half', 0), ('Drawer half', pull)):
            at = lambda up: frame(X, Y, (HOLE / 2 * s, y - move, low + up)); half = part.split()[0].lower(); both = dict(Part=part, Left=s < 0, Length=RUN, Gap=.0133, Seed=seed + s, Edge_wear=WEAR)
            out.append(dict(name=f'{name} {side} ball slide, {half}', group='Ball slide', set=dict(both, Height=.0455, Open=pull if half == 'cabinet' else 0.), mat={'Metal': ZINC, 'Balls': ZINC, 'Plastic': PLASTIC}, at=at(.004), show=ball)); out.append(dict(name=f'{name} {side} roller slide, {half}', group='Drawer slide', set=dict(both, Height=.036), mat={'Metal': STEEL, 'Roller': STEEL}, at=at(0.), show=roller))
        x = SPAN * .27 * s; out.append(pull_at(f'{name} {side} pull', X, DOWN, (x, FACE0 - pull, z + high / 2), seed + 5 + s, show=on * is_style(3, 1, 0))); out.append(knob_at(f'{name} {side} knob', (x, FACE0 - pull, z + high / 2), seed + 7 + s, show=on * is_style(4, 1, 0)))
    return out


def pieces():
    # the top, and two solid sides standing on plastic feet
    out = [board('top', WIDE, DEEP, TOP, X, Y, (-WIDE / 2, 0, UNDER + TOP / 2), 1, Strips=5, Point_spacing=3.5)]; tall, wide, middle = UNDER - FOOT, REAR - FACE, (REAR + FACE) / 2
    for s, n in ((-1, 'left'), (1, 'right')):
        x = (OUTER - PANEL / 2) * s; out.append(board(f'{n} side', tall, wide, PANEL, Z, Y, (x, middle, FOOT), 12 + s, Strips=5, Point_spacing=4.5))
        for y, k in ((FACE + .035, 'front'), (REAR - .035, 'back')): out.append(disc(f'{n} {k} foot', X, FRONT, (x, y, FOOT), 3, .030, FOOT, PLASTIC))
    # the floor of the hanging space, the rail over the doors, and rails between the drawers
    inside = REAR - .026; deep = inside - FACE - .002; front, rear = FACE + .021, inside - .020; plank = dict(Edge_radius=.0012)
    out.append(board('floor', HOLE, deep, RAIL, X, Y, (-HOLE / 2, inside - deep / 2, FLOOR - GAP / 2), 31, Strips=5, Point_spacing=3.5, **plank)); out.append(board('top rail', HOLE, .038, RAIL, X, Y, (-HOLE / 2, front, UNDER - RAIL / 2), 32, **plank))
    for i in range(3):
        for y, n, seed in ((front, 'front', 40), (rear, 'back', 50)): out.append(dict(board(f'{n} rail {i + 1}', HOLE, .038, RAIL, X, Y, (-HOLE / 2, y, LOW + UNIT * i - GAP / 2), seed + i, **plank), show=choose(i, COUNT, 1, 0)))
    # the back, with rails across the outside of it, and the board you kick
    foot = LOW - .0115; out.append(board('back', UNDER - foot - .001, HOLE, .006, Z, X, (0, REAR - .0225, foot + .0005), 21, Edge_radius=.0006, Strips=5, Point_spacing=6.)); out.append(board('kick board', HOLE, foot - FOOT, .019, X, Z, (-HOLE / 2, FACE + .060, (foot + FOOT) / 2), 23))
    for i in range(4): out.append(board(f'outer back rail {i + 1}', HOLE, .070, .019, X, Z, (-HOLE / 2, REAR - .0095, UNDER - .036 - (UNDER - .036 - .060) * (i / 3)), 24 + i))
    # a hat shelf on two cleats, and a rod to hang clothes on
    front = FACE + .090; out.append(dict(board('hat shelf', HOLE, inside - front, RAIL, X, Y, (-HOLE / 2, (inside + front) / 2, HATS), 33, Strips=4, Point_spacing=3.5, **plank), show=SHELF))
    for s, n in ((-1, 'left'), (1, 'right')): out.append(dict(board(f'{n} shelf cleat', inside - front - .02, .038, .019, Y, Z, ((HOLE / 2 - .0095) * s, front + .01, HATS - RAIL / 2 - .019), 35 + s, **plank), show=SHELF)); out.append(disc(f'{n} rod holder', *((Y, Z) if s < 0 else (Z, Y)), (HOLE / 2 * s, middle, ROD), 5 + s, .052, .007, ZINC))
    out.append(metal('clothes rod', 'Metal bar', X, Y, (0, middle, ROD), 8, ZINC, Shape='Straight', Length=HOLE - .002, Bar_width=.027, Section='Round', End_1='Cut', End_2='Cut', Unevenness=0., Hammer_marks=0., Pitting=0.))
    # the doors, and two hooks inside the left one
    out += door('left', -1, when_less(DOORS, 1, 0, 1), 60) + door('right', 1, when_less(DOORS, 2, 0, 1), 70); on = when_less(DOORS, 1, 0, 1) * HOOKS
    for i, f in ((1, .36), (2, .64)):
        at = (LEFT_PIN + EDGE + LEAF * f, DOORBACK, UNDER - .420); out.append(disc(f'towel hook {i} plate', Z, X, at, 80 + i, .030, .003, ZINC, on='left door pivot', show=on)); out.append(dict(metal(f'towel hook {i}', 'Metal bar', Y, BACK, (at[0], at[1] + HOOK[0], at[2] + HOOK[1]), 82 + i, ZINC, Shape='Hook', Length=.032, Height=.050, Bar_width=.006, Section='Round', End_1='Cut', End_2='Ball', Ball_size=.011, Unevenness=0., Hammer_marks=0., Pitting=0.), on='left door pivot', show=on))
    for i in range(3): out += drawer(f'drawer {i + 1}', LOW + UNIT * (COUNT - 1 - i), UNIT - GAP, least(OPENS[i], REACH), 101 + 20 * i, choose(i, COUNT, 1, 0))
    return [dict(p, then=[('Wardrobe finish', FINISH)]) for p in out]
HOOK = (.0055, .012)   # the back of the hook is welded to its plate


def own_groups(got, mats):
    import finish; return [finish.build('Wardrobe finish', mats, [('Wood', WOODS), ('Wood', [w + ' end grain' for w in WOODS])])]
