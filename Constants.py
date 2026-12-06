import math

# Master Scale: 1 meter = 50 pixels (700 px sky = 14 meters)
pixels_meter = 50.0

# Physical screen constants
floor = 700
width = 1400
height = 800
ground_height = height - floor

# Colors
red_color = (220, 40, 40)
green_color = (40, 200, 90)
blue_color = (50, 140, 240)
white_color = (255, 255, 255)
black_color = (0, 0, 0)

# Planet Physics (Converted cleanly to pixel-meter units)
PLANETS = {
    "earth": {
        "name": "EARTH",
        "g": 9.81 * pixels_meter,                 # px/s^2
        "R": 6.371e6 * pixels_meter,              # px
        "rho0": 1.225 / (pixels_meter ** 3),      # kg/px^3
        "H": 8500.0 * pixels_meter,               # Scale height in px
    },
    "mars": {
        "name": "MARS",
        "g": 3.72 * pixels_meter,                 # px/s^2
        "R": 3.3895e6 * pixels_meter,             # px
        "rho0": 0.020 / (pixels_meter ** 3),      # kg/px^3
        "H": 11100.0 * pixels_meter,              # Scale height in px
    }
}

# Standard Aerodynamic Shape Presets (Textbook Cd values)
SHAPES = {
    "dart": {
        "name": "Streamlined Dart",
        "Cd": 0.04,
        "radius": 22,
        "area": math.pi * (22 ** 2),
        "color": (50, 190, 255),
    },
    "sphere": {
        "name": "Sphere",
        "Cd": 0.47,
        "radius": 22,
        "area": math.pi * (22 ** 2),
        "color": (235, 55, 55),
    },
    "cube": {
        "name": "Cube / Block",
        "Cd": 1.05,
        "radius": 22,
        "area": (44 ** 2),
        "color": (165, 110, 255),
    },
    "plate": {
        "name": "Flat Plate",
        "Cd": 1.28,
        "radius": 26,
        "area": math.pi * (26 ** 2),
        "color": (250, 195, 50),
    }
}

# User-adjustable mass limits (in kg)
DEFAULT_MASS = 2.0
MIN_MASS = 0.5
MAX_MASS = 20.0
MASS_STEP = 0.5

# Sky & Ground Colors for Earth
sky_top = (70, 165, 235)
sky_bottom = (185, 230, 255)
sun_color = (255, 240, 150)
sun_glow = (255, 248, 200)
cloud_white = (250, 252, 255)
cloud_shadow = (220, 235, 245)
distant_hill = (115, 195, 130)
dirt_main = (139, 90, 43)
dirt_deep = (105, 65, 30)
dirt_pebble = (165, 115, 65)
grass_bright = (85, 200, 30)
grass_mid = (65, 165, 20)
grass_outline = (35, 100, 10)

# Sky & Ground Colors for Mars
sky_top1 = (135, 65, 45)
sky_bottom1 = (225, 155, 105)
sun_color1 = (235, 245, 255)
sun_glow1 = (195, 210, 225)
dust_cloud = (215, 145, 100)
dust_shadow1 = (180, 110, 75)
distant_mesa = (175, 95, 65)
mesa_shadow = (150, 78, 52)
regolith_main = (180, 75, 45)
regolith_deep = (120, 45, 28)
regolith_pebble = (205, 105, 65)
crust_top = (210, 95, 55)
crust_mid = (175, 70, 40)
crust_outline = (95, 35, 20)