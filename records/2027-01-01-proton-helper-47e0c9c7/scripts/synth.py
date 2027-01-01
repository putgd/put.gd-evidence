"""A made-up full-screen desktop that covers everything else while put.gd captures the screen."""
import gi; gi.require_version('Gtk','4.0'); from gi.repository import Gtk, Gdk
def go(app):
    w=Gtk.ApplicationWindow(application=app,title='Made-up desktop'); a=Gtk.DrawingArea()
    def draw(_,c,W,H):
        for i in range(24): c.set_source_rgb(.10+.02*i,.35+.01*i,.55-.01*i); c.rectangle(W*i/24,0,W/24+1,H); c.fill()
        for i in range(6):
            c.set_source_rgb(.97,.97,.95); c.rectangle(90+(i%3)*610,110+(i//3)*460,540,390); c.fill(); c.set_source_rgb(.1,.1,.2)
            c.select_font_face('Sans'); c.set_font_size(30); c.move_to(120+(i%3)*610,165+(i//3)*460); c.show_text('Made-up window %d'%(i+1)); c.set_font_size(20)
            for k in range(9): c.move_to(120+(i%3)*610,210+(i//3)*460+k*30); c.show_text('Sample line %d of window %d, nothing real'%(k+1,i+1))
    a.set_draw_func(draw); w.set_child(a); w.fullscreen(); w.present()
a=Gtk.Application(application_id='gd.put.lab.synthetic'); a.connect('activate',go); a.run()
