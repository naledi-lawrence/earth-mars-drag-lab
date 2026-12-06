from collections import deque
import pygame
from Constants import floor


class TelemetryGraph:
    def __init__(self, x=20, y=20, width=380, panel_height=125, max_samples=600):
        self.x = x
        self.y = y
        self.width = width
        self.panel_height = panel_height
        self.gap = 8
        self.max_samples = max_samples

        self.time = 0.0
        self.prev_vy = 0.0

        self.alt_history = deque(maxlen=max_samples)
        self.vel_history = deque(maxlen=max_samples)
        self.acc_history = deque(maxlen=max_samples)
        self.drag_history = deque(maxlen=max_samples)

        self.panel = pygame.Surface((width, panel_height), pygame.SRCALPHA)
        self.panel.fill((20, 15, 18, 180))

        self.font = pygame.font.SysFont("consolas", 13, bold=True)

    def reset(self):
        self.time = 0.0
        self.prev_vy = 0.0
        self.alt_history.clear()
        self.vel_history.clear()
        self.acc_history.clear()
        self.drag_history.clear()

    def update(self, dt, ball):
        if dt <= 0 or not ball.active:
            return

        self.time += dt

        altitude = max(0.0, floor - (ball.y + ball.get_half_height()))
        vy_up = -ball.vy
        ay_up = (vy_up - self.prev_vy) / dt
        self.prev_vy = vy_up
        drag_up = -ball.drag_ay

        self.alt_history.append(altitude)
        self.vel_history.append(vy_up)
        self.acc_history.append(ay_up)
        self.drag_history.append(drag_up)

    def _draw_panel(self, surface, top_y, title, data, color, min_val, max_val, zero_line=False):
        rect = pygame.Rect(self.x, top_y, self.width, self.panel_height)
        surface.blit(self.panel, rect.topleft)
        pygame.draw.rect(surface, (235, 165, 115), rect, 2)

        pad_left, pad_right, pad_top, pad_bottom = 52, 14, 24, 14
        plot_x = rect.x + pad_left
        plot_y = rect.y + pad_top
        plot_w = rect.width - pad_left - pad_right
        plot_h = rect.height - pad_top - pad_bottom

        mid_val = (max_val + min_val) / 2.0
        for frac, val in [(1.0, max_val), (0.5, mid_val), (0.0, min_val)]:
            gy = int(plot_y + plot_h * (1.0 - frac))
            line_color = (120, 110, 115) if (zero_line and abs(val) < 1e-3) else (60, 52, 56)
            pygame.draw.line(surface, line_color, (plot_x, gy), (plot_x + plot_w, gy), 1)
            lbl = self.font.render(f"{val:>5.0f}", True, (200, 190, 185))
            surface.blit(lbl, (rect.x + 4, gy - 7))

        pygame.draw.line(surface, (210, 190, 180), (plot_x, plot_y), (plot_x, plot_y + plot_h), 1)

        if len(data) >= 2:
            points = []
            val_range = max_val - min_val
            for i, val in enumerate(data):
                px = plot_x + (i / (self.max_samples - 1)) * plot_w
                clamped = max(min_val, min(max_val, val))
                norm = (clamped - min_val) / val_range
                py = plot_y + plot_h - norm * plot_h
                points.append((int(px), int(py)))

            pygame.draw.lines(surface, color, False, points, 2)
            pygame.draw.circle(surface, (255, 255, 255), points[-1], 3)

        current = data[-1] if data else 0.0
        header = self.font.render(f"{title}: {current:6.1f}", True, color)
        surface.blit(header, (rect.x + 10, rect.y + 5))

    def draw(self, surface):
        step = self.panel_height + self.gap

        # 1. Position y(t)
        self._draw_panel(
            surface, self.y, f"POS y(t) [t={self.time:4.1f}s]",
            self.alt_history, (90, 235, 160), 0.0, float(floor), zero_line=False
        )

        # 2. Vertical Velocity vy(t) [px/s]
        self._draw_panel(
            surface, self.y + step, "VEL vy(t) [px/s]",
            self.vel_history, (95, 200, 255), -800.0, 800.0, zero_line=True
        )

        # 3. Net Vertical Acceleration ay(t) [px/s^2]
        self._draw_panel(
            surface, self.y + 2 * step, "NET ACC ay(t) [px/s²]",
            self.acc_history, (255, 130, 95), -600.0, 1000.0, zero_line=True
        )

        # 4. Drag Acceleration a_drag(t) [px/s^2]
        self._draw_panel(
            surface, self.y + 3 * step, "DRAG ACC [px/s²]",
            self.drag_history, (250, 215, 90), -60.0, 60.0, zero_line=True
        )