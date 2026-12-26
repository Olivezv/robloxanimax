"""Chunk 01: The House at the End of the Lane. Twelve connected cinematic shots."""
from anima import *


def room(n, cold=False):
    sky('#172238' if cold else '#24150F', '#050812' if cold else '#0B0808',
        '#25324A' if cold else '#342018', .32)
    K.room(16, 18, 9, floor=K.wood('#211711', '#62402A', planks=.9),
           wall=K.wood('#211A17', '#49332A', planks=.7))
    lamp((-.8, 1.2, 6.1), 1250, n, swing=1.2)
    light('key', 'SPOT', (-3.8, -4.5, 6.8), 1850 if not cold else 1250,
          '#D9B17C' if not cold else '#7898D4', target=(0, 1, 2.8), spot=58, shadow=True)
    light('rim', 'AREA', (3.5, 3.5, 4.2), 260, '#6685B8', target=(0, 0, 2.5), size=2)
    motes((-3, -2, .3), (3, 4, 5.8), 16 if not cold else 26, n,
          '#F0C58B' if not cold else '#8CB8FF', s=.018, glow=1.7)


def clock(at=(3.5, 3.0, 4.1), n=240):
    K.cyl('clock_body', .72, .22, at, F('#49301E', .72), .08, verts=48, rot=(90, 0, 0))
    K.cyl('clock_face', .59, .04, (at[0], at[1]-.14, at[2]), F('#E9D6AD', .8), .015, verts=48, rot=(90, 0, 0))
    hand = K.box('clock_hand', (.045, .045, .42), (at[0], at[1]-.19, at[2]+.16), F('#33251B', .6))
    mv(hand, (1, (at[0], at[1]-.19, at[2]+.16)),
       (n//2, (at[0], at[1]-.19, at[2]+.16)),
       (n//2+3, (at[0]+.18, at[1]-.19, at[2]+.16)),
       (n, (at[0]+.18, at[1]-.19, at[2]+.16)), ease='BEZIER')


def wall_seam(n, x=1.8, y=4.7, z=2.6, glow=False):
    trim = K.wood('#34231B', '#8A6547', planks=.15)
    K.box('panel_top', (1.45, .12, .08), (x, y, z+.78), trim)
    K.box('panel_bottom', (1.45, .12, .08), (x, y, z-.78), trim)
    K.box('panel_left', (.08, .12, 1.55), (x-.72, y, z), trim)
    K.box('panel_right', (.08, .12, 1.55), (x+.72, y, z), trim)
    K.cyl('latch', .10, .08, (x, y-.10, z-.48), F('#C59B4D', .5), .02, verts=24, rot=(90, 0, 0))
    if glow:
        light('panel_glow', 'AREA', (x, y-1.4, z), 90, '#76A9FF', target=(x, y, z), size=1.2)


def s01(n):
    mood('night', az=145)
    ground('#30313A', wet=True, size=180)
    K.box('house', (10, 8, 6), (0, 8, 3), F('#9B8D78', .8))
    K.box('roof', (11, 5, .45), (0, 8, 6.2), K.wood('#28252B', '#51434A'), rot=(-7, 0, 0))
    for x in (-3.2, 3.2):
        K.box('shutter', (.8, .18, 1.5), (x, 3.88, 4.0), K.wood('#24463F', '#41685A'))
    K.box('window_glow', (1.35, .12, 1.7), (0, 3.82, 4), K.emit('#8EBBFF', 1.4))
    light('window_light', 'AREA', (0, 2.4, 4), 75, '#85AFFF', target=(0, 8, 3), size=1.5)
    for i in range(7):
        K.box('rain', (.018, .018, 1.1), (R.uniform(-7, 7), R.uniform(-2, 8), R.uniform(1, 8)), K.emit('#9CBCEB', .7))
    Cam((1, (0, -20, 8), (0, 7, 3.1), 30, 8),
        (n//2, (0, -14, 6.5), (0, 7, 3.2), 34, 7),
        (n, (0, -10, 5.2), (0, 7, 3.4), 38, 6), hand=.035)


def s02(n):
    room(n)
    K.box('bed_frame', (4.8, 2.7, .45), (-1.3, 1.8, .65), K.wood('#3B2419', '#79502E'))
    K.box('mattress', (4.6, 2.5, .42), (-1.3, 1.8, .98), F('#B8A58C', .9))
    K.box('blanket', (4.1, 2.0, .22), (-1.3, 1.6, 1.28), F('#5A7185', .8))
    clock(n=n)
    a = Toy('anak', (-1.2, 1.2, 1.35), 0, .74, 'sleep')
    a.pose(1, head=(8, 0, 0), arm_l=(12, 0, 0), arm_r=(12, 0, 0), tip=(0, 0))
    a.pose(n//2, head=(2, 0, 0)); a.face(n//2, 'sleep'); a.life(n, .55)


def s03(n):
    room(n); clock(n=n)
    a = Toy('anak', (-.9, 1.0, 0), 0, .74, 'wide')
    a.pose(1, at=(-.9, 1.0, 0), arm_l=(12, 4, 0), arm_r=(12, 4, 0))
    a.hit(n//3, 5, head=(-10, 0, 0), torso=(-5, 0, 0)).face(n//3, 'wide')
    a.look(n//2, 0, .4); a.face(n//2+8, 'worry'); a.life(n, .8)
    Cam((1, (-2.4, -6.5, 3.0), (-.5, 1.0, 2.7), 42, 3.5),
        (n, (-1.0, -5.0, 2.8), (-.5, 1.0, 2.8), 48, 3.0), hand=.07)


def s04(n):
    room(n)
    K.box('door', (2.5, .22, 4.5), (4.5, 4.5, 2.25), K.wood('#2B1A13', '#795032'))
    a = Toy('anak', (-1.0, 1.0, 0), 0, .74, 'worry')
    g = Toy('nenek', (4.0, 2.2, 0), -35, 1.0, 'neutral')
    g.walk(1, n//2, (4.0, 2.2), (1.9, 1.2), stride=7, swing=12)
    g.pose(n//2, arm_l=(25, 8, 0), head=(5, 0, 0))
    g.face(n//2, 'soft').look(n//2, -.2, .2); g.face(n//2+10, 'worry')
    a.look(n//2, .3, .1); a.face(n//2+5, 'ask')
    g.life(n); a.life(n, .7)
    Cam((1, (1, -8, 4.1), (1, 1.8, 2.8), 38, 4),
        (n, (.2, -6.5, 3.6), (1.2, 1.7, 2.8), 42, 3.5), hand=.04)


def s05(n):
    room(n, cold=True); wall_seam(n, x=1.2, y=4.7, z=2.8)
    a = Toy('anak', (-1.1, 1.2, 0), 12, .74, 'ask')
    g = Toy('nenek', (2.9, 2.5, 0), -25, 1.0, 'stern')
    g.pose(1, arm_l=(8, 0, 0), arm_r=(10, 0, 0))
    g.hit(n//3, 5, arm_r=(55, 20, 0), head=(-12, 0, 0)).face(n//3, 'stern')
    a.face(n//2, 'worry').look(n//2, .25, .15)
    g.life(n); a.life(n, .7)
    Cam((1, (-3.5, -7, 3.8), (1, 2.5, 2.9), 35, 4),
        (n, (-1.5, -5.7, 3.3), (1, 2.7, 2.9), 43, 3.4), hand=.05)


def s06(n):
    room(n, cold=True); clock(at=(0, 4.5, 3.6), n=n)
    Cam((1, (1.4, -4.8, 4.2), (0, 4.3, 3.6), 48, 2.2),
        (n//2, (.2, -3.8, 3.8), (0, 4.3, 3.6), 56, 1.8),
        (n, (-.7, -3.5, 3.6), (0, 4.3, 3.6), 58, 1.6), hand=.025)


def s07(n):
    room(n, cold=True); wall_seam(n, x=1.5, y=4.7, z=2.7)
    for i in range(12):
        K.box('falling_dust', (.035, .035, .12), (R.uniform(.7, 2.3), 4.4, R.uniform(2.0, 3.8)), K.emit('#B7A58E', .5))
    a = Toy('anak', (-1.5, 1.1, 0), 12, .74, 'wide')
    a.hit(n//3, 4, head=(-14, 0, 0), arm_r=(48, 16, 0)).face(n//3, 'wide')
    a.pose(n//2, at=(-1.1, 1.1, 0), yaw=8); a.face(n//2+8, 'worry'); a.life(n, .8)
    Cam((1, (-3.0, -7.0, 3.4), (1.2, 3.4, 2.8), 36, 4),
        (n, (-1.4, -5.8, 3.0), (1.4, 3.7, 2.7), 43, 3.2), hand=.08)


def s08(n):
    room(n, cold=True)
    K.box('hall_runner', (3.5, 8, .06), (0, 1.8, .04), F('#4B3430', .8))
    clock(at=(2.5, 7.5, 4.1), n=n)
    a = Toy('anak', (-2.0, -1.0, 0), 0, .74, 'worry')
    g = Toy('nenek', (-3.1, -2.4, 0), 20, 1.0, 'sad')
    a.walk(1, int(n*.78), (-2.0, -1.0), (-.1, 4.0), stride=7, swing=18)
    a.pose(int(n*.8), arm_l=(12, 4, 0), arm_r=(12, 4, 0))
    g.walk(1, int(n*.62), (-3.1, -2.4), (-2.0, 1.0), stride=8, swing=10)
    g.pose(int(n*.65), head=(-10, 0, 0))
    a.life(n); g.life(n, .7)
    Cam((1, (0, -9, 3.4), (-2, 1, 2.5), 32, 5),
        (n, (-.4, -3.5, 3.0), (-.3, 2.2, 2.7), 36, 4), hand=.07)


def s09(n):
    room(n, cold=True); wall_seam(n, x=1.2, y=4.6, z=2.7)
    a = Toy('anak', (-.8, 1.2, 0), 0, .74, 'worry')
    a.pose(1, arm_r=(5, 0, 0), head=(4, 0, 0))
    a.hit(n//2, 6, arm_r=(78, 4, 0), head=(-8, 0, 0))
    a.face(n//2+4, 'wide').look(n//2+4, .1, .1)
    a.pose(n-8, arm_r=(45, 4, 0)); a.life(n, .7)
    Cam((1, (-1.4, -5.5, 3.0), (1.2, 4.4, 2.7), 50, 2.2),
        (n, (-.5, -3.7, 2.8), (1.2, 4.5, 2.7), 58, 1.8), hand=.035)


def s10(n):
    room(n, cold=True); wall_seam(n, x=1.2, y=4.7, z=2.7, glow=True)
    panel = K.box('hidden_panel', (1.35, .12, 1.5), (1.2, 4.72, 2.7), K.wood('#39261C', '#785137'))
    mv(panel, (1, (1.2, 4.72, 2.7)), (n//3, (1.2, 4.72, 2.7)),
       (n//2, (2.6, 4.72, 2.7)), (n, (2.8, 4.72, 2.7)), ease='BEZIER')
    a = Toy('anak', (-.7, 1.0, 0), 0, .74, 'wide')
    a.hit(n//2, 5, at=(-.2, 1.0, 0), torso=(-6, 0, 0)).face(n//2, 'wide')
    a.look(n//2+6, .3, .3); a.life(n, .75)
    Cam((1, (2.8, -6.5, 2.3), (1.2, 4.5, 2.7), 36, 3),
        (n//2, (1.8, -5.0, 2.5), (1.2, 4.5, 2.7), 43, 2.8),
        (n, (.8, -3.8, 2.6), (1.4, 4.5, 2.7), 48, 2.4), hand=.05)


def s11(n):
    room(n)
    wall_seam(n, x=1.2, y=4.7, z=2.7, glow=True)
    K.box('hidden_room_floor', (4.0, 3.0, .12), (1.4, 6.4, .1), K.wood('#3A2B20', '#70513B'))
    K.box('little_table', (2.0, 1.0, .18), (1.5, 6.0, 1.6), K.wood('#38251A', '#8B623C'))
    K.box('photo_frame', (.95, .16, 1.25), (1.5, 5.45, 2.45), K.wood('#6A4428', '#B58A4F'))
    K.box('photo_glass', (.75, .04, 1.02), (1.5, 5.34, 2.45), F('#D7D0BE', .5))
    K.box('photo_shadow', (.55, .03, .8), (1.5, 5.30, 2.45), F('#46536A', .4))
    a = Toy('anak', (-.6, 1.2, 0), 0, .74, 'wide')
    a.walk(1, int(n*.55), (-.6, 1.2), (.2, 3.2), stride=8, swing=12)
    a.face(int(n*.6), 'worry').look(int(n*.6), .2, .1); a.life(n, .7)
    Cam((1, (-2.2, -6.5, 3.2), (1.4, 5.6, 2.4), 32, 5),
        (n//2, (-.4, -4.2, 3.0), (1.4, 5.7, 2.5), 40, 3.8),
        (n, (1.2, -3.4, 2.7), (1.5, 5.4, 2.4), 52, 2.6), hand=.035)


def s12(n):
    room(n, cold=True); wall_seam(n, x=1.2, y=4.7, z=2.7, glow=True)
    K.box('photo_frame', (.95, .16, 1.25), (1.5, 5.45, 2.45), K.wood('#6A4428', '#B58A4F'))
    shadow = K.box('photo_shadow', (.55, .03, .8), (1.5, 5.30, 2.45), K.emit('#15243D', .8))
    mv(shadow, (1, (1.5, 5.30, 2.45)), (n//3, (1.5, 5.30, 2.45)),
       (n//2, (1.5, 5.22, 2.45)), (n, (1.5, 5.10, 2.45)), ease='BEZIER')
    a = Toy('anak', (-.5, 1.0, 0), 0, .74, 'wide')
    g = Toy('nenek', (-2.5, 1.8, 0), 25, 1.0, 'worry')
    a.hit(n//2, 5, head=(-14, 0, 0)).face(n//2, 'wide')
    g.walk(1, n//3, (-2.5, 1.8), (-2.9, 2.1), stride=8, swing=8)
    g.hit(n//2+4, 4, arm_r=(48, 8, 0), torso=(-8, 0, 0)).face(n//2+4, 'worry')
    a.look(n//2+6, -.3, .2); a.life(n, .7); g.life(n, .7)
    Cam((1, (-2.8, -7.0, 3.4), (1.2, 4.8, 2.7), 35, 4),
        (n//2, (-1.0, -5.0, 3.0), (1.3, 4.8, 2.7), 44, 3.2),
        (n, (-.4, -4.0, 2.8), (1.4, 4.8, 2.7), 50, 2.8), hand=.08)
