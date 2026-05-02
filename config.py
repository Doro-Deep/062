import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRID_SIZE = 50
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
PINK = (255, 192, 203)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)
LIGHT_GRAY = (211, 211, 211)
KITCHEN_COLOR = (255, 235, 205)
PATH_COLOR = (200, 200, 200)

TOWER_TYPES = {
    "chili": {
        "name": "辣椒炮",
        "cost": 100,
        "damage": 25,
        "range": 150,
        "fire_rate": 1000,
        "color": RED,
        "description": "发射火球，造成高额伤害",
        "projectile_color": ORANGE,
        "projectile_speed": 8
    },
    "ice_cream": {
        "name": "冰淇淋减速塔",
        "cost": 80,
        "damage": 10,
        "range": 120,
        "fire_rate": 1500,
        "color": PINK,
        "description": "发射冰冻弹，减速敌人",
        "slow_effect": 0.5,
        "slow_duration": 2000,
        "projectile_color": BLUE,
        "projectile_speed": 6
    },
    "hamburger": {
        "name": "汉堡护盾塔",
        "cost": 150,
        "damage": 5,
        "range": 100,
        "fire_rate": 2000,
        "color": BROWN,
        "description": "范围攻击，同时攻击多个敌人",
        "aoe_radius": 80,
        "projectile_color": YELLOW,
        "projectile_speed": 4
    }
}

ENEMY_TYPES = {
    "snack_monster": {
        "name": "零食小怪",
        "health": 100,
        "speed": 1.5,
        "reward": 20,
        "color": GREEN,
        "size": 30
    },
    "chocolate_goblin": {
        "name": "巧克力哥布林",
        "health": 200,
        "speed": 2,
        "reward": 40,
        "color": PURPLE,
        "size": 35
    },
    "cake_titan": {
        "name": "蛋糕泰坦",
        "health": 500,
        "speed": 1,
        "reward": 100,
        "color": ORANGE,
        "size": 45
    }
}

WAVE_CONFIG = [
    {
        "wave_number": 1,
        "enemies": [
            {"type": "snack_monster", "count": 5, "interval": 1000}
        ],
        "start_delay": 3000
    },
    {
        "wave_number": 2,
        "enemies": [
            {"type": "snack_monster", "count": 8, "interval": 800},
            {"type": "chocolate_goblin", "count": 2, "interval": 2000}
        ],
        "start_delay": 2000
    },
    {
        "wave_number": 3,
        "enemies": [
            {"type": "snack_monster", "count": 10, "interval": 600},
            {"type": "chocolate_goblin", "count": 5, "interval": 1500}
        ],
        "start_delay": 2000
    },
    {
        "wave_number": 4,
        "enemies": [
            {"type": "chocolate_goblin", "count": 8, "interval": 1000},
            {"type": "cake_titan", "count": 1, "interval": 5000}
        ],
        "start_delay": 2000
    },
    {
        "wave_number": 5,
        "enemies": [
            {"type": "snack_monster", "count": 15, "interval": 500},
            {"type": "chocolate_goblin", "count": 8, "interval": 800},
            {"type": "cake_titan", "count": 2, "interval": 4000}
        ],
        "start_delay": 2000
    }
]

MAP_PATH = [
    (0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (4, 2), (4, 1), (5, 1), (6, 1), (7, 1),
    (7, 2), (7, 3), (7, 4), (7, 5), (8, 5), (9, 5), (10, 5), (11, 5), (11, 4),
    (11, 3), (12, 3), (13, 3), (14, 3), (15, 3)
]

TOWER_SPOTS = [
    (2, 2), (2, 4), (3, 2), (3, 4), (5, 2), (5, 0), (6, 2), (6, 0),
    (8, 4), (8, 6), (9, 4), (9, 6), (10, 4), (10, 6), (12, 2), (12, 4),
    (13, 2), (13, 4), (14, 2), (14, 4)
]

STARTING_GOLD = 300
STARTING_LIVES = 20
