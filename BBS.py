import os
import sys
import pygame
from Quantity import Ball
from Constants import width, height, floor, pixels_meter, SHAPES, MASS_STEP
from Environment import features
from Mars_Environment import mars_features
from PS import TelemetryGraph
from SoundFx import soundeff

# Center the window on screen so the top title bar & X button stay visible
os.environ["SDL_VIDEO_CENTERED"] = "1"

pygame.init()
Screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Earth vs. Mars Aerodynamic Drag Lab  [ESC to Exit]")
pygame.event.pump()  # Ensure Windows grants immediate keyboard/mouse focus

fps = 60
Clock = pygame.time.Clock()

envs = {
    "earth": features(),
    "mars": mars_features()
}
current_planet = "earth"

ball = Ball()
Graph = TelemetryGraph()
sfx = soundeff()

font_sm = pygame.font.SysFont("consolas", 14, bold=True)
font_md = pygame.font.SysFont("consolas", 16, bold=True)

# Clickable control buttons cleanly spaced across the 1400px bottom bar
buttons = {
    "earth": pygame.Rect(14, 728, 120, 48),
    "mars": pygame.Rect(140, 728, 120, 48),

    "dart": pygame.Rect(272, 728, 136, 48),
    "sphere": pygame.Rect(414, 728, 136, 48),
    "cube": pygame.Rect(556, 728, 136, 48),
    "plate": pygame.Rect(698, 728, 136, 48),

    "mass_down": pygame.Rect(846, 728, 42, 48),
    "mass_up": pygame.Rect(1030, 728, 42, 48),

    "action": pygame.Rect(1084, 728, 196, 48),
    "exit": pygame.Rect(1288, 728, 98, 48),
}


def draw_button(surface, rect, line1, line2="", active=False, accent=(90, 210, 140)):
    bg = (45, 40, 45) if not active else (65, 60, 68)
    border = accent if active else (150, 140, 135)
    pygame.draw.rect(surface, bg, rect, border_radius=6)
    pygame.draw.rect(surface, border, rect, 2, border_radius=6)

    t1 = font_sm.render(line1, True, (255, 250, 240))
    if line2:
        t2 = font_sm.render(line2, True, accent if active else (195, 190, 185))
        surface.blit(t1, (rect.centerx - t1.get_width() // 2, rect.y + 7))
        surface.blit(t2, (rect.centerx - t2.get_width() // 2, rect.y + 26))
    else:
        surface.blit(t1, (rect.centerx - t1.get_width() // 2, rect.centery - t1.get_height() // 2))


run = True
while run:
    dt = Clock.tick(fps) / 1000.0
    dt = min(dt, 0.05)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        # Mouse Click Handling (Buttons vs. Sky Placement)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = event.pos

            if buttons["exit"].collidepoint(mx, my):
                run = False

            elif buttons["earth"].collidepoint(mx, my):
                current_planet = "earth"
                ball.set_planet("earth")
                Graph.reset()
                sfx.play_reset()
            elif buttons["mars"].collidepoint(mx, my):
                current_planet = "mars"
                ball.set_planet("mars")
                Graph.reset()
                sfx.play_reset()

            elif buttons["dart"].collidepoint(mx, my):
                ball.set_shape("dart")
                Graph.reset()
                sfx.play_reset()
            elif buttons["sphere"].collidepoint(mx, my):
                ball.set_shape("sphere")
                Graph.reset()
                sfx.play_reset()
            elif buttons["cube"].collidepoint(mx, my):
                ball.set_shape("cube")
                Graph.reset()
                sfx.play_reset()
            elif buttons["plate"].collidepoint(mx, my):
                ball.set_shape("plate")
                Graph.reset()
                sfx.play_reset()

            elif buttons["mass_down"].collidepoint(mx, my):
                ball.change_mass(-MASS_STEP)
                sfx.play_release()
            elif buttons["mass_up"].collidepoint(mx, my):
                ball.change_mass(MASS_STEP)
                sfx.play_release()

            elif buttons["action"].collidepoint(mx, my):
                if not ball.active:
                    ball.release()
                    sfx.play_release()
                else:
                    ball.reset_to_start()
                    Graph.reset()
                    sfx.play_reset()

            # Click anywhere above the ground to set initial height & position
            elif my < floor and not ball.active:
                ball.set_start_position(mx, my)
                Graph.reset()
                sfx.play_release()

        # Keyboard Shortcuts
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                run = False
            elif event.key == pygame.K_SPACE:
                if not ball.active and not ball.at_rest:
                    ball.release()
                    sfx.play_release()
            elif event.key == pygame.K_r:
                ball.reset_to_start()
                Graph.reset()
                sfx.play_reset()
            elif event.key in (pygame.K_e, pygame.K_p):
                current_planet = "mars" if (event.key == pygame.K_p and current_planet == "earth") else "earth"
                ball.set_planet(current_planet)
                Graph.reset()
                sfx.play_reset()
            elif event.key == pygame.K_m:
                current_planet = "mars"
                ball.set_planet("mars")
                Graph.reset()
                sfx.play_reset()

            elif event.key == pygame.K_1:
                ball.set_shape("dart")
                Graph.reset()
                sfx.play_reset()
            elif event.key == pygame.K_2:
                ball.set_shape("sphere")
                Graph.reset()
                sfx.play_reset()
            elif event.key == pygame.K_3:
                ball.set_shape("cube")
                Graph.reset()
                sfx.play_reset()
            elif event.key == pygame.K_4:
                ball.set_shape("plate")
                Graph.reset()
                sfx.play_reset()

            elif event.key in (pygame.K_LEFT, pygame.K_MINUS):
                ball.change_mass(-MASS_STEP)
                sfx.play_release()
            elif event.key in (pygame.K_RIGHT, pygame.K_EQUALS):
                ball.change_mass(MASS_STEP)
                sfx.play_release()

    # Updates
    env = envs[current_planet]
    env.update()

    if ball.active:
        ball.move(dt, sfx)
        Graph.update(dt, ball)

    # Render World & Telemetry
    env.draw_sky(Screen)
    env.draw_ground(Screen)
    ball.draw(Screen)
    Graph.draw(Screen)

    # Render Interactive Lab Control Bar in the Bottom Ground Strip
    draw_button(Screen, buttons["earth"], "EARTH [E]", "g=9.81 ρ=1.23", current_planet == "earth", (95, 220, 120))
    draw_button(Screen, buttons["mars"], "MARS [M]", "g=3.72 ρ=0.02", current_planet == "mars", (255, 145, 85))

    draw_button(Screen, buttons["dart"], "[1] Dart", f"Cd = {SHAPES['dart']['Cd']}", ball.shape_key == "dart", SHAPES["dart"]["color"])
    draw_button(Screen, buttons["sphere"], "[2] Sphere", f"Cd = {SHAPES['sphere']['Cd']}", ball.shape_key == "sphere", SHAPES["sphere"]["color"])
    draw_button(Screen, buttons["cube"], "[3] Cube", f"Cd = {SHAPES['cube']['Cd']}", ball.shape_key == "cube", SHAPES["cube"]["color"])
    draw_button(Screen, buttons["plate"], "[4] Plate", f"Cd = {SHAPES['plate']['Cd']}", ball.shape_key == "plate", SHAPES["plate"]["color"])

    # Mass Control Readout & +/- Buttons
    draw_button(Screen, buttons["mass_down"], "-0.5", "", False)
    mass_box = pygame.Rect(892, 728, 134, 48)
    pygame.draw.rect(surface=Screen, color=(35, 30, 35), rect=mass_box, border_radius=6)
    pygame.draw.rect(surface=Screen, color=(180, 175, 170), rect=mass_box, width=2, border_radius=6)
    m_lbl1 = font_sm.render(f"MASS: {ball.mass:4.1f} kg", True, (255, 250, 240))
    m_lbl2 = font_sm.render("[Left / Right]", True, (185, 180, 175))
    Screen.blit(m_lbl1, (mass_box.centerx - m_lbl1.get_width() // 2, mass_box.y + 7))
    Screen.blit(m_lbl2, (mass_box.centerx - m_lbl2.get_width() // 2, mass_box.y + 26))
    draw_button(Screen, buttons["mass_up"], "+0.5", "", False)

    # Drop / Reset Action Button
    if not ball.active:
        draw_button(Screen, buttons["action"], "DROP [SPACE]", "Click sky = height", True, (90, 235, 160))
    else:
        draw_button(Screen, buttons["action"], "RESET [R]", "Back to setup", True, (255, 120, 100))

    # Direct Exit Button
    draw_button(Screen, buttons["exit"], "EXIT", "[ESC]", True, (235, 75, 75))

    # Floating Altitude Marker next to the Object in Setup Mode
    if not ball.active:
        h_meters = ball.get_altitude_px() / pixels_meter
        alt_tag = font_md.render(f"h₀ = {h_meters:4.2f} m", True, (255, 255, 255))
        Screen.blit(alt_tag, (int(ball.x) + ball.radius + 10, int(ball.y) - 8))

    pygame.display.update()

pygame.quit()
sys.exit()