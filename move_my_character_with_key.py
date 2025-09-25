from pico2d import *

width = 1080
height = 720
open_canvas(width,height)




def run_animation(name:str):
    global frame
    global character
    global width, height
    clear_canvas()
    TUK_bg.draw(width // 2, height // 2, width, height)
    character = load_image(f"{name}.png")
    size = frame_info[name][1]
    max_frame_size = frame_info[name][0]
    if flip:
        character.clip_composite_draw(frame * size, 0, size, size, 0, 'h', g_x, g_y, 200, 200)
    else:
        character.clip_draw(frame * size, 0, size, size, g_x, g_y, 200, 200)
    frame = (frame + 1) % max_frame_size
    update_canvas()


def handle_events():
    global running,x_dir,y_dir
    global flip
    global ani_name
    global frame
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT:
                x_dir += 1
                flip = False
            elif event.key == SDLK_LEFT:
                x_dir -= 1
                flip = True
            elif event.key == SDLK_UP:
                y_dir += 1
            elif event.key == SDLK_DOWN:
                y_dir -= 1
            elif event.key == SDLK_ESCAPE:
                running = False
            if x_dir != 0 or y_dir != 0:
                ani_name = 'Walk'
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                x_dir -= 1
                if x_dir != 0:
                    flip = True
            elif event.key == SDLK_LEFT:
                x_dir += 1
                if x_dir != 0:
                    flip = False
            elif event.key == SDLK_UP:
                y_dir -= 1
            elif event.key == SDLK_DOWN:
                y_dir += 1
            if x_dir == 0 and y_dir == 0:
                ani_name = 'Idle'
                frame = 0






frame_info = {
    'Idle' : (4,128),
    'Walk' : (10,128)
}

TUK_bg = load_image('TUK_GROUND.png')
character = load_image('Idle.png')

g_x = width // 2
g_y = height // 2
x_dir = 0
y_dir = 0

frame = 0
ani_name = 'Idle'

running = True
flip = False


while running:
    run_animation(ani_name)
    handle_events()
    g_x += x_dir *5
    if (g_x < 20 or g_x >width -20):
        g_x -= x_dir * 5
    g_y += y_dir *5
    if (g_y < 100 or g_y > height -15):
        g_y -= y_dir * 5
    delay(0.05)

close_canvas()
