import json
import os
import sys
import time
from pathlib import Path

import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, GLib

root = Path(sys.argv[1])
width, height, count, step = map(int, sys.argv[2:6])
x,y=int(os.environ.get("S9027_X","128")),int(os.environ.get("S9027_Y","32"))
sticky = os.environ.get("S9027_CASE") == "sticky"
header, footer = (40, 40) if sticky else (0, 0)
visible = height-header-footer
offset = int(os.environ.get("S9027_INITIAL_OFFSET", "0"))
point = None
foreign_tick = 0
foreign_anchor = None
app = Gtk.Window(title="Scroll acceptance synthetic ruler")
app.set_decorated(False)
canvas = Gtk.DrawingArea()
app.set_child(canvas)

def paint(_area, cr, w, h):
    cr.set_source_rgb(.75, .1, .61)
    cr.paint()
    cr.rectangle(x,y,width,height)
    cr.clip()
    if foreign_tick and (root/"reference-repeating").is_file():
        for inset in range(0,height,40):
            cr.set_source_rgb(.48,.64,.39)
            cr.rectangle(x,y+inset,width,20)
            cr.fill()
            cr.set_source_rgb(.36,.53,.28)
            cr.rectangle(x,y+inset+20,width,20)
            cr.fill()
        return
    if foreign_tick:
        cr.set_source_rgb((foreign_tick%14)/35,.49,.26)
        cr.paint()
        cr.set_source_rgb(1,.93,.74)
        cr.select_font_face("Sans")
        cr.set_font_size(71)
        cr.move_to(x+43,y+100+foreign_tick%50)
        cr.show_text("Different test page")
        return
    if sticky:
        for yy, label, rgb in ((y,"Sticky header",(.16,.25,.39)), (y+height-footer,"Sticky footer",(.17,.39,.25))):
            cr.set_source_rgb(*rgb)
            cr.rectangle(x,yy,width,40)
            cr.fill()
            cr.set_source_rgb(1,1,1)
            cr.select_font_face("Sans")
            cr.set_font_size(23)
            cr.move_to(x+24,yy+27)
            cr.show_text(label)
    cr.rectangle(x,y+header,width,visible)
    cr.clip()
    cr.translate(x,y+header-offset)
    cr.select_font_face("Sans")
    cr.set_font_size(23)
    for row in range(max(0, offset // 40), min(count, (offset+visible+39)//40)):
        top = row*40
        cr.set_source_rgb(.76+.16*(row%2), .83, .97)
        cr.rectangle(0, top, width, 40)
        cr.fill()
        cr.set_source_rgb(.04, .06, .11)
        cr.move_to(24, top+28)
        cr.show_text(f"Synthetic row {row:03}")
        for bit in range(10):
            level = .08 if row & (1 << bit) else .97
            cr.set_source_rgb(level, level, level)
            cr.rectangle(360+bit*56, top+3, 52, 34)
            cr.fill()
        for col in range(max(19,(width-965)//16)):
            level = ((row*571+col*941+row*col*47)%997)/997
            cr.set_source_rgb(level, 1-level, .31)
            cr.rectangle(965+col*16, top, 16, 40)
            cr.fill()
    print(json.dumps(dict(event="draw", ns=time.monotonic_ns(), offset=offset)), flush=True)

def wheel(_control, dx, dy):
    global offset,foreign_tick,foreign_anchor
    request=root/"next-wheel-page"
    changed=False
    if request.is_file():
        changed=True
        action=request.read_text().strip()
        request.replace(root/"applied-wheel-page")
        if action=="foreign":
            foreign_anchor,foreign_tick=offset,1
        elif action=="restore" and foreign_anchor is not None:
            offset,foreign_tick,foreign_anchor=foreign_anchor,0,None
        else:
            raise ValueError(action)
    if not foreign_tick and not changed:
        offset = max(0, min(count*40-visible, offset+step*(1 if dy>0 else -1 if dy<0 else 0)))
    print(json.dumps(dict(event="wheel", ns=time.monotonic_ns(), dx=dx, dy=dy, offset=offset, point=point)), flush=True)
    canvas.queue_draw()
    return True

def motion(_control, mx, my):
    global point
    point = [round(mx), round(my)]
    print(json.dumps(dict(event="motion", ns=time.monotonic_ns(), point=point)), flush=True)

def status():
    global offset,foreign_tick,foreign_anchor
    reset=root/"reference-restore"
    if reset.is_file():
        reset.unlink()
        foreign_tick=0
        foreign_anchor=None
        canvas.queue_draw()
    if (root/"reference-foreign").is_file() or foreign_tick:
        foreign_tick+=1
        canvas.queue_draw()
    change = root/"reference-offset"
    if change.is_file():
        requested = int(change.read_text())
        if requested != offset:
            offset = requested
            canvas.queue_draw()
    temporary = root/"fixture.next"
    temporary.write_text(json.dumps(dict(active=app.is_active(), point=point, offset=offset,
                                         size=[canvas.get_width(),canvas.get_height()])))
    temporary.replace(root/"fixture.json")
    return True

canvas.set_draw_func(paint)
pointer = Gtk.EventControllerMotion.new()
pointer.connect("motion", motion)
canvas.add_controller(pointer)
scroll = Gtk.EventControllerScroll.new(Gtk.EventControllerScrollFlags.VERTICAL | Gtk.EventControllerScrollFlags.DISCRETE)
scroll.connect("scroll", wheel)
canvas.add_controller(scroll)
if os.environ.get("S9027_WINDOWED_RULER")=="1":
    app.maximize()
else:
    app.fullscreen()
app.present()
GLib.timeout_add(110,status)
GLib.MainLoop().run()
