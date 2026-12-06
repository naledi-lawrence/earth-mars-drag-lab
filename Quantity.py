import math
import pygame
from Constants import PLANETS, SHAPES, DEFAULT_MASS, MIN_MASS, MAX_MASS, width, floor


class Ball:
    def __init__(self, x=width * 0.62, y=120):
        self.start_x = x
        self.start_y = y
        self.x = x
        self.y = y

        self.vx = 0.0
        self.vy = 0.0
        self.ax = 0.0
        self.ay = 0.0
        self.drag_ay = 0.0
        self.current_rho = 0.0

        self.planet_key = "earth"
        self.shape_key = "sphere"
        self.mass = DEFAULT_MASS
        self._apply_shape_props()

        self.active = False
        self.at_rest = False

    def _apply_shape_props(self):
        s = SHAPES[self.shape_key]
        self.radius = s["radius"]
        self.Cd = s["Cd"]
        self.area = s["area"]
        self.color = s["color"]

    def get_half_height(self):
        """Returns the vertical distance from center to bottom edge of the shape."""
        return 8 if self.shape_key == "plate" else self.radius

    def set_planet(self, planet_key):
        self.planet_key = planet_key
        self.reset_to_start()

    def set_shape(self, shape_key):
        self.shape_key = shape_key
        self._apply_shape_props()
        self.reset_to_start()

    def change_mass(self, delta):
        """Adjusts object mass within [MIN_MASS, MAX_MASS] when in Setup Mode."""
        if not self.active:
            self.mass = round(max(MIN_MASS, min(MAX_MASS, self.mass + delta)), 1)

    def set_start_position(self, x, y):
        """Lets the user click anywhere in the sky to set initial height & x."""
        half_h = self.get_half_height()
        self.start_x = max(430 + self.radius, min(width - self.radius, x))
        self.start_y = max(half_h + 10, min(floor - half_h, y))
        self.reset_to_start()

    def reset_to_start(self):
        self.x = self.start_x
        self.y = self.start_y
        self.vx = 0.0
        self.vy = 0.0
        self.ax = 0.0
        self.ay = 0.0
        self.drag_ay = 0.0
        self.active = False
        self.at_rest = False

    def release(self):
        """Drops the object from rest."""
        if not self.active and not self.at_rest:
            self.active = True

    def get_altitude_px(self):
        return max(0.0, floor - (self.y + self.get_half_height()))

    def move(self, dt, sfx=None):
        if not self.active or self.at_rest:
            self.vy = 0.0
            self.ay = 0.0
            self.drag_ay = 0.0
            return

        planet = PLANETS[self.planet_key]
        h = self.get_altitude_px()
        half_h = self.get_half_height()

        # 1. Altitude-dependent gravity: g(h) = g0 * (R / (R + h))^2
        gravity = planet["g"] * (planet["R"] / (planet["R"] + h)) ** 2

        # 2. Barometric atmospheric density: rho(h) = rho0 * exp(-h / H)
        self.current_rho = planet["rho0"] * math.exp(-h / planet["H"])

        # 3. Quadratic aerodynamic drag opposing velocity: Fd = 0.5 * rho(h) * v^2 * Cd * A
        drag_force = 0.5 * self.current_rho * abs(self.vy) * self.vy * self.Cd * self.area
        self.drag_ay = -drag_force / self.mass
        if sfx:
            sfx.play_drag_rush(self.drag_ay)

        self.ay = gravity + self.drag_ay

        # Kinematics integration
        self.vx += self.ax * dt
        self.vy += self.ay * dt
        self.y += self.vy * dt
        self.x += self.vx * dt

        # Ground collision & bounce using true bottom edge
        if self.y + half_h >= floor:
            self.y = floor - half_h
            if self.vy > 0:
                if sfx:
                    sfx.play_bounce(self.vy)
                rebound_vy = -self.vy * 0.80
                if abs(rebound_vy) < gravity * dt * 1.5:
                    self.vy = 0.0
                    self.ay = 0.0
                    self.drag_ay = 0.0
                    self.at_rest = True
                else:
                    self.vy = rebound_vy

    def draw(self, surface):
        ix, iy = int(self.x), int(self.y)
        r = self.radius
        half_h = self.get_half_height()

        # Dashed height guide line while waiting in Setup Mode
        if not self.active and not self.at_rest:
            for dash_y in range(iy + half_h, floor, 14):
                pygame.draw.line(surface, (255, 255, 255), (ix, dash_y), (ix, min(dash_y + 7, floor)), 2)

        # Render distinct geometry for each shape
        if self.shape_key == "sphere":
            pygame.draw.circle(surface, self.color, (ix, iy), r)
            pygame.draw.circle(surface, (30, 30, 30), (ix, iy), r, 2)

        elif self.shape_key == "dart":
            pts = [(ix, iy + r), (ix - r + 4, iy - r), (ix, iy - r + 6), (ix + r - 4, iy - r)]
            pygame.draw.polygon(surface, self.color, pts)
            pygame.draw.polygon(surface, (30, 30, 30), pts, 2)

        elif self.shape_key == "cube":
            rect = pygame.Rect(ix - r, iy - r, r * 2, r * 2)
            pygame.draw.rect(surface, self.color, rect)
            pygame.draw.rect(surface, (30, 30, 30), rect, 2)

        elif self.shape_key == "plate":
            rect = pygame.Rect(ix - r - 6, iy - half_h, (r + 6) * 2, half_h * 2)
            pygame.draw.rect(surface, self.color, rect, border_radius=4)
            pygame.draw.rect(surface, (30, 30, 30), rect, 2)