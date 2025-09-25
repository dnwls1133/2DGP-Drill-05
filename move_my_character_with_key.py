from pico2d import *

def run_animation():
    pass


def handle_events():
    pass

open_canvas()

TUK_bg = load_image('TUK_GROUND.png')
character = load_image('idle.png')

running = True

while running:
    run_animation()
    handle_events()
    pass