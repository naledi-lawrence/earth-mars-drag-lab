import pygame
from Constants import (
    width, height, floor, sky_bottom1, sky_top1, sun_color1, sun_glow1,
    dust_cloud, dust_shadow1, distant_mesa, mesa_shadow, regolith_deep,
    regolith_pebble, regolith_main, crust_mid, crust_top, crust_outline
)


class mars_features:
    def __init__(self):
        self.sky_surface = self._create_sky_gradient()
        self.dust_wisps = [
            [150, 120, 160, 22, 0.35],
            [580, 180, 210, 18, 0.25],
            [950, 95, 180, 24, 0.40],
            [1260, 165, 140, 16, 0.20],
        ]
        self.pebbles = []
        for x in range(30, width, 70):
            self.pebbles.append((x, floor + 44 + (x % 24), 8 + (x % 6), regolith_deep))
            self.pebbles.append((x + 32, floor + 70 + (x % 18), 5 + (x % 4), regolith_pebble))

    def _create_sky_gradient(self):
        """Creates a vertical Martian gradient from rusty red-brown to butterscotch."""
        surface = pygame.Surface((width, floor))
        for y in range(floor):
            ratio = y / floor
            r = int(sky_top1[0] * (1 - ratio) + sky_bottom1[0] * ratio)
            g = int(sky_top1[1] * (1 - ratio) + sky_bottom1[1] * ratio)
            b = int(sky_top1[2] * (1 - ratio) + sky_bottom1[2] * ratio)
            pygame.draw.line(surface, (r, g, b), (0, y), (width, y))
        return surface

    def update(self):
        """Drifts the thin dust streaks across the Martian sky."""
        for wisp in self.dust_wisps:
            wisp[0] += wisp[4]
            if wisp[0] - wisp[2] > width:
                wisp[0] = -wisp[2]

    def draw_sky(self, surface):
        surface.blit(self.sky_surface, (0, 0))

        # Distant, smaller Martian sun with its signature pale blue dust halo
        sun_pos = (1180, 130)
        pygame.draw.circle(surface, sun_glow1, sun_pos, 52)
        pygame.draw.circle(surface, sun_color1, sun_pos, 32)

        # Thin horizontal dust streaks
        for x, y, w, h, _ in self.dust_wisps:
            ix, iy = int(x), int(y)
            pygame.draw.ellipse(surface, dust_shadow1, (ix, iy + 4, w, h))
            pygame.draw.ellipse(surface, dust_cloud, (ix - 10, iy, w, h))

        # Distant flat-topped Martian mesas along the horizon
        left_mesa = [(40, floor), (120, floor - 110), (310, floor - 110), (410, floor)]
        right_mesa = [(860, floor), (960, floor - 140), (1190, floor - 140), (1310, floor)]
        center_ridge = [(360, floor), (540, floor - 65), (740, floor - 55), (900, floor)]

        pygame.draw.polygon(surface, mesa_shadow, center_ridge)
        pygame.draw.polygon(surface, distant_mesa, left_mesa)
        pygame.draw.polygon(surface, distant_mesa, right_mesa)

    def draw_ground(self, surface):
        ground_height = height - floor

        # 1. Base iron-oxide Martian soil
        pygame.draw.rect(surface, regolith_main, (0, floor, width, ground_height))

        # 2. Darker deep bedrock band at the bottom
        pygame.draw.rect(surface, regolith_deep, (0, floor + 65, width, ground_height - 65))

        # 3. Underground rocks and mineral deposits
        for px, py, radius, color in self.pebbles:
            pygame.draw.circle(surface, color, (px, py), radius)

        # 4. Top dusty surface crust
        crust_depth = 18
        pygame.draw.rect(surface, crust_top, (0, floor, width, crust_depth))

        # 5. Scalloped sedimentary rock layers underneath the crust
        scallop_radius = 16
        for x in range(0, width + scallop_radius, scallop_radius * 2):
            center = (x, floor + crust_depth - 4)
            pygame.draw.circle(surface, crust_mid, center, scallop_radius)
            pygame.draw.circle(surface, crust_top, (x, center[1] - 3), scallop_radius - 2)
            arc_rect = pygame.Rect(
                x - scallop_radius,
                center[1] - scallop_radius,
                scallop_radius * 2,
                scallop_radius * 2
            )
            pygame.draw.arc(surface, crust_outline, arc_rect, 3.14, 6.28, 2)

        # 6. Small jagged Martian rocks sitting on the surface
        for x in range(35, width, 95):
            rock_points = [
                (x, floor),
                (x + 4, floor - 7),
                (x + 11, floor - 9),
                (x + 16, floor)
            ]
            pygame.draw.polygon(surface, crust_top, rock_points)
            pygame.draw.lines(surface, crust_outline, False, rock_points, 2)

        # 7. Crisp dark rust surface border line
        pygame.draw.line(surface, crust_outline, (0, floor), (width, floor), 4)

    def draw(self, surface):
        self.draw_sky(surface)
        self.draw_ground(surface)