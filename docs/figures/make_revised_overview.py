"""Editable overview variants; run from any directory. Originals remain intact."""
from pathlib import Path
import random
import re
import ctypes as C
import make_figures as f

ROOT = Path(__file__).resolve().parent / 'revised-overview'
CENTRES = [735, 865, 995, 1125]

def grey(s):
    def desaturate(match):
        colour = match.group(0)[1:]
        r, g, b = (int(colour[i:i+2], 16) for i in (0, 2, 4))
        value = max(133, round(.2126*r + .7152*g + .0722*b))
        return '#'+format(value, '02x')*3
    s = re.sub(r'#[0-9a-fA-F]{6}\b', desaturate, s)
    for marker in ('aGreen', 'aInk', 'aBlue', 'aOrange'):
        s = s.replace('url(#'+marker+')', 'url(#aGrey)')
    return s

def create(variant):
    parts = f.fig1_parts('en')
    b = parts['crate'][:3]
    rng = random.Random(17)
    # Discrete harvested leaves and stems, no continuous surface or liquid fill.
    for row in range(5):
        for col in range(23):
            x = 124 + col * 18 + rng.uniform(-4, 4)
            y = 885 + row * 18 + rng.uniform(-7, 7)
            angle = rng.uniform(-65, 65)
            sprig = f.path('M0,11 Q-3,1 0,-10', stroke=f.GREEN, w=1.4)
            sprig += '<ellipse cx="-5" cy="-4" rx="6" ry="3" transform="rotate(35 -5 -4)" fill="#009E73"/>'
            sprig += '<ellipse cx="5" cy="-9" rx="6" ry="3" transform="rotate(-35 5 -9)" fill="#48a87c"/>'
            b.append(f'<g transform="translate({x:.2f} {y:.2f}) rotate({angle:.2f})">{sprig}</g>')
    b.append(f.path('M110,830 V978 H550 V830', stroke=f.INK, w=5, join='miter', cap='square'))
    parts['crate'] = b
    # One continuous channel boundary with the three negative spaces from sketch.
    d = '''M908,500 C908,550 850,566 804,605
    C763,639 772,675 748,708 C726,739 723,763 723,790
    L747,790 C747,752 768,730 800,707
    C829,732 853,754 853,790 L877,790
    C877,741 859,718 840,694 C820,669 833,637 862,620
    C892,603 916,588 930,568
    C944,588 968,603 998,620 C1027,637 1040,669 1020,694
    C1001,718 983,741 983,790 L1007,790
    C1007,754 1031,732 1060,707 C1092,730 1113,752 1113,790
    L1137,790 C1137,763 1134,739 1112,708
    C1088,675 1097,639 1056,605 C1010,566 952,550 952,500 Z'''
    b = [f.path('M878,466 L908,500 M982,466 L952,500', w=3), f.path(d, fill='#f0f0f0', w=3)]
    # Open inlet and outlets.
    b.append(f.line(910,500,950,500,stroke='#f0f0f0',w=4))
    for c in CENTRES:
        b.append(f.line(c-10,790,c+10,790,stroke='#f0f0f0',w=4))
    b.append(f.path('M930,493 L930,540',stroke=f.GREEN,w=3.5,marker='aGreen'))
    parts['branching'] = b
    # Identical oblique projection for each independent front-to-back conveyor.
    b = []
    for c in CENTRES:
        b.append(f.path(f'M{c-52},1030 L{c-28},994 H{c+58} L{c+34},1030 Z',fill='#bdbdbd',w=2.5))
        b.append(f.path(f'M{c-43},1024 L{c-25},998 H{c+49} L{c+31},1024 Z',fill='#e9e9e9',w=1.5))
        b.append(f.rect(c-52,1026,86,12,fill='#bdbdbd',sw=2,rx=6))
        for xx in (c-45,c+27):
            b.append(f.circle(xx,1032,3,fill='white',sw=1.3))
        b.append(f.path(f'M{c-46},964 L{c-42},1008 L{c+42},1008 L{c+46},964',fill=f.CARD,w=3,join='miter'))
        b.append(f.rect(c+47,1007,6,8,fill=f.ORANGE,sw=1))
    parts['trays'] = b
    parts['callouts'][4] = f.callout(5,1150,610,1058,615)
    parts['note'] = [f.text(40,1090,'Schematic overview; four separate parallel conveyors (shown in oblique view).',size=21,fill=f.GREY,italic=True)]
    if variant != 'full-colour':
        # Component 4 is shared by Trunk (1–4) and Tree (4–8).
        numbers = range(1, 5) if variant == 'trunk-grey' else range(4, 9)
        keys = ('crate', 'trunk', 'chamber', 'valve') if variant == 'trunk-grey' else ('valve', 'branching', 'buckets', 'trays')
        for key in keys:
            parts[key] = [grey(s) for s in parts[key]]
        for n in numbers:
            parts['callouts'][n-1] = grey(parts['callouts'][n-1])
            for i in range(1+(n-1)*3, 1+n*3):
                parts['legend'][i] = grey(parts['legend'][i])
    body = ''.join('<g id="'+key+'">'+''.join(value)+'</g>' for key,value in parts.items())
    return f.svg(1680,1110,body)

def render(p):
    lib = '/Applications/Inkscape.app/Contents/Resources/lib/'
    r = C.CDLL(lib+'librsvg-2.2.dylib')
    c = C.CDLL(lib+'libcairo.2.dylib')
    def bind(lib, name, args, ret):
        fn = getattr(lib,name); fn.argtypes=args; fn.restype=ret; return fn
    ptr=C.c_void_p; dbl=C.c_double; integer=C.c_int
    handle=bind(r,'rsvg_handle_new_from_file',[C.c_char_p,ptr],ptr)(str(p).encode(),None)
    assert handle
    class Box(C.Structure):
        _fields_=[('x',dbl),('y',dbl),('width',dbl),('height',dbl)]
    draw=bind(r,'rsvg_handle_render_document',[ptr,ptr,C.POINTER(Box),ptr],integer)
    create=bind(c,'cairo_create',[ptr],ptr)
    destroy=bind(c,'cairo_destroy',[ptr],None)
    finish=bind(c,'cairo_surface_destroy',[ptr],None)
    for kind in ('png','pdf'):
        target=str(p.with_suffix('.'+kind)).encode()
        if kind=='png':
            surface=bind(c,'cairo_image_surface_create',[integer,integer,integer],ptr)(0,3360,2220)
        else:
            surface=bind(c,'cairo_pdf_surface_create',[C.c_char_p,dbl,dbl],ptr)(target,1008,666)
        ctx=create(surface)
        box=Box(0,0,3360 if kind=='png' else 1008,2220 if kind=='png' else 666)
        assert draw(handle,ctx,C.byref(box),None)
        if kind=='png':
            assert bind(c,'cairo_surface_write_to_png',[ptr,C.c_char_p],integer)(surface,target)==0
        destroy(ctx); finish(surface)

if __name__ == '__main__':
    ROOT.mkdir(exist_ok=True)
    for variant in ('full-colour','trunk-grey','tree-grey'):
        p = ROOT / (variant+'.svg')
        p.write_text(create(variant))
        render(p)
    print(ROOT)
