import pygame
from Constants import (
    sky_bottom, sky_top, sun_color, sun_glow, cloud_shadow, cloud_white,
    height, width, floor, distant_hill, dirt_main, dirt_deep,
    dirt_pebble, grass_bright, grass_mid, grass_outline
)


class features:
    def __init__(self):
        self.sky_surface = self._create_sky_gradient()
        self.clouds = [
            [180, 110, 1.0, 0.25],
            [560, 170, 0.8, 0.18],
            [980, 95, 1.2, 0.30],
            [1280, 190, 0.7, 0.15],
        ]
        self.pebbles = []
        for x in range(30, width, 75):
            self.pebbles.append((x, floor + 42 + (x % 25), 7 + (x % 5), dirt_deep))
            self.pebbles.append((x + 35, floor + 68 + (x % 20), 4 + (x % 4), dirt_pebble))

    def _create_sky_gradient(self):
        """Creates a smooth vertical gradient from SKY_TOP to SKY_BOTTOM."""
        surface = pygame.Surface((width, floor))
        for y in range(floor):
            ratio = y / floor
            r = int(sky_top[0] * (1 - ratio) + sky_bottom[0] * ratio)
            g = int(sky_top[1] * (1 - ratio) + sky_bottom[1] * ratio)
            b = int(sky_top[2] * (1 - ratio) + sky_bottom[2] * ratio)
            pygame.draw.line(surface, (r, g, b), (0, y), (width, y))
        return surface

    def update(self):
        """Gently drifts the clouds across the sky."""
        for cloud in self.clouds:
            cloud[0] += cloud[3]
            if cloud[0] - 120 > width:
                cloud[0] = -120

    def draw_sky(self, surface):
        surface.blit(self.sky_surface, (0, 0))

        # Sun with soft outer glow
        sun_pos = (1180, 120)
        pygame.draw.circle(surface, sun_glow, sun_pos, 65)
        pygame.draw.circle(surface, sun_color, sun_pos, 48)

        # Fluffy multi-circle clouds
        for x, y, scale, _ in self.clouds:
            ix, iy = int(x), int(y)
            r1 = int(28 * scale)
            r2 = int(38 * scale)
            r3 = int(26 * scale)

            pygame.draw.circle(surface, cloud_shadow, (ix - r1, iy + 5), r1)
            pygame.draw.circle(surface, cloud_shadow, (ix, iy + 5), r2)
            pygame.draw.circle(surface, cloud_shadow, (ix + r1, iy + 5), r3)

            pygame.draw.circle(surface, cloud_white, (ix - r1, iy), r1)
            pygame.draw.circle(surface, cloud_white, (ix, iy - int(8 * scale)), r2)
            pygame.draw.circle(surface, cloud_white, (ix + r1, iy), r3)

        # Distant rolling hills along the horizon
        pygame.draw.circle(surface, distant_hill, (220, floor + 120), 260)
        pygame.draw.circle(surface, distant_hill, (680, floor + 160), 310)
        pygame.draw.circle(surface, distant_hill, (1180, floor + 110), 280)

    def draw_ground(self, surface):
        ground_height = height - floor

        # 1. Base dirt layer
        pygame.draw.rect(surface, dirt_main, (0, floor, width, ground_height))

        # 2. Darker deep subsoil band at the bottom
        pygame.draw.rect(surface, dirt_deep, (0, floor + 65, width, ground_height - 65))

        # 3. Underground pebbles and texture spots
        for px, py, radius, color in self.pebbles:
            pygame.draw.circle(surface, color, (px, py), radius)

        # 4. Main bright green grass strip
        grass_depth = 20
        pygame.draw.rect(surface, grass_bright, (0, floor, width, grass_depth))

        # 5. Hanging scalloped grass tufts
        tuft_radius = 14
        for x in range(0, width + tuft_radius, tuft_radius * 2):
            center = (x, floor + grass_depth - 4)
            pygame.draw.circle(surface, grass_mid, center, tuft_radius)
            pygame.draw.circle(surface, grass_bright, (x, center[1] - 3), tuft_radius - 2)
            arc_rect = pygame.Rect(x - tuft_radius, center[1] - tuft_radius, tuft_radius * 2, tuft_radius * 2)
            pygame.draw.arc(surface, grass_outline, arc_rect, 3.14, 6.28, 2)

        # 6. Small grass blades poking slightly above the floor line
        for x in range(15, width, 45):
            blade_points = [
                (x, floor),
                (x + 4, floor - 8),
                (x + 8, floor)
            ]
            pygame.draw.polygon(surface, grass_bright, blade_points)
            pygame.draw.lines(surface, grass_outline, False, blade_points, 2)

        # 7. Crisp top ground border line
        pygame.draw.line(surface, grass_outline, (0, floor), (width, floor), 4)

    def draw(self, surface):
        self.draw_sky(surface)
        self.draw_ground(surface)