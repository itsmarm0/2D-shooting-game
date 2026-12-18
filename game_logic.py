"""Window-independent simulation for the 2D shooting game."""
from dataclasses import dataclass, field
import random

WIDTH, HEIGHT = 1149, 648
PLAYER_WIDTH, PLAYER_HEIGHT = 150, 150
ENEMY_WIDTH, ENEMY_HEIGHT = 100, 100
FIRE_INTERVAL = 0.20
ENEMY_INTERVAL = 5.0
ARMY_INTERVAL = 10.0
STEP = 1 / 60


@dataclass
class Body:
    x: float
    y: float
    width: int
    height: int
    speed: float = 0.0

    def overlaps(self, other: "Body") -> bool:
        return (self.x < other.x + other.width and self.x + self.width > other.x
                and self.y < other.y + other.height and self.y + self.height > other.y)


@dataclass
class Game:
    rng: random.Random = field(default_factory=random.Random)
    player: Body = field(default_factory=lambda: Body((WIDTH - PLAYER_WIDTH) / 2, HEIGHT - 225,
                                                       PLAYER_WIDTH, PLAYER_HEIGHT))
    bullets: list[Body] = field(default_factory=list)
    enemies: list[Body] = field(default_factory=list)
    armies: list[Body] = field(default_factory=list)
    lives: int = 5
    coins: int = 0
    velocity: float = 0.0
    enemy_bonus: float = 0.0
    enemy_timer: float = 0.0
    army_timer: float = 0.0
    fire_timer: float = 0.0
    elapsed: float = 0.0

    @property
    def game_over(self) -> bool:
        return self.lives <= 0

    def spawn_enemy(self) -> Body:
        return Body(self.rng.uniform(0, WIDTH - ENEMY_WIDTH),
                    self.rng.uniform(-130, -100), ENEMY_WIDTH, ENEMY_HEIGHT,
                    self.rng.uniform(45, 85))

    def spawn_army(self) -> Body:
        return Body(self.rng.uniform(0, WIDTH - ENEMY_WIDTH),
                    self.rng.uniform(-130, -100), ENEMY_WIDTH, ENEMY_HEIGHT,
                    self.rng.uniform(35, 55))

    def adjust_difficulty(self, direction: int) -> None:
        self.enemy_bonus = max(0.0, min(180.0, self.enemy_bonus + direction * 15))

    def step(self, dt: float, direction: int = 0, firing: bool = False) -> bool:
        """Advance one simulation step; return True when a shot is emitted."""
        if self.game_over or dt <= 0:
            return False
        self.elapsed += dt
        if direction:
            self.velocity = max(-300, min(300, self.velocity + direction * 720 * dt))
        elif self.velocity > 0:
            self.velocity = max(0, self.velocity - 1080 * dt)
        else:
            self.velocity = min(0, self.velocity + 1080 * dt)
        self.player.x += self.velocity * dt
        if self.player.x <= 0 or self.player.x >= WIDTH - PLAYER_WIDTH:
            self.player.x = max(0, min(WIDTH - PLAYER_WIDTH, self.player.x))
            self.velocity = 0

        self.fire_timer = max(0.0, self.fire_timer - dt)
        fired = firing and self.fire_timer <= 1e-9
        if fired:
            self.bullets.append(Body(self.player.x + self.player.width / 2 - 3,
                                     self.player.y, 6, 14, -420))
            self.fire_timer = FIRE_INTERVAL

        self.enemy_timer += dt
        while self.enemy_timer + 1e-9 >= ENEMY_INTERVAL:
            self.enemy_timer -= ENEMY_INTERVAL
            self.enemies.append(self.spawn_enemy())
        self.army_timer += dt
        while self.army_timer + 1e-9 >= ARMY_INTERVAL:
            self.army_timer -= ARMY_INTERVAL
            self.armies.append(self.spawn_army())

        for bullet in self.bullets:
            bullet.y += bullet.speed * dt
        self.bullets = [bullet for bullet in self.bullets if bullet.y + bullet.height > 0]
        for enemy in self.enemies:
            enemy.y += (enemy.speed + self.enemy_bonus) * dt
        self.enemies = [self.spawn_enemy() if enemy.y > HEIGHT else enemy
                        for enemy in self.enemies]

        # As in the original, allies that reach the bottom safely grant one life.
        for army in self.armies:
            army.y += army.speed * dt
            if army.y > HEIGHT:
                self.lives += 1
        self.armies = [army for army in self.armies if army.y <= HEIGHT]

        # Each bullet can hit one enemy; each enemy can contribute only once.
        surviving_bullets = []
        for bullet in self.bullets:
            target = next((enemy for enemy in self.enemies if bullet.overlaps(enemy)), None)
            if target is None:
                surviving_bullets.append(bullet)
            else:
                self.enemies = [enemy for enemy in self.enemies if enemy is not target]
                self.coins += 100
        self.bullets = surviving_bullets

        # Preserve the original rule: one life lost per collision event/frame.
        remaining = [enemy for enemy in self.enemies if not self.player.overlaps(enemy)]
        if len(remaining) != len(self.enemies):
            self.lives = max(0, self.lives - 1)
        self.enemies = remaining
        return fired
