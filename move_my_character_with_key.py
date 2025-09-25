from pico2d import *


def run_animation():
    pass


def handle_events():
    pass
frame_info = {
    'idle' : (4,128),
    'walk' : (10,128)
}

TUK_bg = load_image('TUK_GROUND.png')
character = load_image('idle.png')
width = TUK_bg.width
height = TUK_bg.height
g_x = width // 2
g_y = height // 2
frame = 0


running = True



open_canvas()

while running:
    run_animation()
    handle_events()
    pass