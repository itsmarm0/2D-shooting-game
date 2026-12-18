"""Runnable Pygame version with optional original art and sound."""
from pathlib import Path
import random
import pygame

from game_logic import Game, Body, WIDTH, HEIGHT, STEP

ROOT = Path(__file__).resolve().parent
NAVY = (11, 18, 35)
WHITE = (232, 242, 253)
MUTED = (148, 176, 205)
CYAN = (63, 219, 235)
CORAL = (255, 105, 120)
GOLD = (253, 208, 91)
GREEN = (91, 228, 164)


def asset(name, size, fallback, opaque=False):
    for path in (ROOT / "assets" / name, ROOT / name):
        if path.is_file():
            try:
                image = pygame.image.load(str(path))
                image = image.convert() if opaque else image.convert_alpha()
                return pygame.transform.smoothscale(image, size)
            except (pygame.error, OSError):
                pass
    return fallback(size)


def ship(size, color, ally=False):
    """Original, minimal geometric artwork for missing image files."""
    w, h = size
    s = pygame.Surface(size, pygame.SRCALPHA)
    pygame.draw.polygon(s, (30, 50, 75), [(w*.5,h*.08),(w*.94,h*.82),
                                           (w*.70,h*.72),(w*.5,h*.90),
                                           (w*.30,h*.72),(w*.06,h*.82)])
    pygame.draw.polygon(s, color, [(w*.5,h*.10),(w*.87,h*.80),(w*.5,h*.67),(w*.13,h*.80)], 4)
    pygame.draw.polygon(s, WHITE, [(w*.5,h*.25),(w*.62,h*.61),(w*.38,h*.61)])
    if ally:
        pygame.draw.circle(s, GREEN, (w//2,h//2), max(5,w//10))
        pygame.draw.line(s, NAVY,(w*.44,h*.5),(w*.56,h*.5),3)
        pygame.draw.line(s, NAVY,(w*.5,h*.44),(w*.5,h*.56),3)
    return s


def background(size):
    s = pygame.Surface(size)
    s.fill(NAVY)
    rng = random.Random(41)
    for _ in range(150):
        x, y = rng.randrange(size[0]), rng.randrange(size[1])
        shade = rng.randint(50, 130)
        pygame.draw.circle(s,(shade,shade+12,shade+25),(x,y),rng.choice([1,1,2]))
    for y in range(0,size[1],72):
        pygame.draw.line(s,(19,30,49),(0,y),(size[0],y))
    return s


def heart(size):
    s = pygame.Surface(size, pygame.SRCALPHA)
    w,h=size
    pygame.draw.circle(s,CORAL,(int(w*.33),int(h*.36)),int(w*.22))
    pygame.draw.circle(s,CORAL,(int(w*.67),int(h*.36)),int(w*.22))
    pygame.draw.polygon(s,CORAL,[(w*.12,h*.40),(w*.88,h*.40),(w*.5,h*.88)])
    return s


def coin(size):
    s=pygame.Surface(size,pygame.SRCALPHA)
    center=(size[0]//2,size[1]//2)
    pygame.draw.circle(s,GOLD,center,size[0]//2-2)
    pygame.draw.circle(s,(125,86,25),center,size[0]//3,2)
    return s


def load_sound():
    if not pygame.mixer.get_init():
        return None
    for path in (ROOT / "assets" / "shoot.wav", ROOT / "shoot.wav"):
        if path.is_file():
            try:
                return pygame.mixer.Sound(str(path))
            except (pygame.error, OSError):
                pass
    return None


def draw_body(screen, image, body: Body):
    screen.blit(image,(round(body.x),round(body.y)))


def draw(screen, model, art, fonts, paused=False):
    small, normal, big = fonts
    screen.blit(art["background"],(0,0))
    for unit in model.enemies:
        draw_body(screen,art["enemy"],unit)
    for unit in model.armies:
        draw_body(screen,art["army"],unit)
    for bullet in model.bullets:
        pygame.draw.rect(screen,GOLD,pygame.Rect(round(bullet.x),round(bullet.y),bullet.width,bullet.height),border_radius=2)
    draw_body(screen,art["player"],model.player)

    hud=pygame.Surface((WIDTH,79),pygame.SRCALPHA)
    hud.fill((9,17,31,235))
    screen.blit(hud,(0,0))
    screen.blit(art["heart"],(24,17))
    screen.blit(normal.render(str(model.lives),True,WHITE),(68,22))
    screen.blit(art["coin"],(154,17))
    screen.blit(normal.render(f"{model.coins:,}",True,WHITE),(198,22))
    screen.blit(small.render(f"Danger  +{int(model.enemy_bonus)}",True,MUTED),(354,28))
    controls=small.render("A/D OR ARROWS  MOVE    SPACE  FIRE    +/-  SPEED    P  PAUSE",True,MUTED)
    screen.blit(controls,(WIDTH-controls.get_width()-22,28))

    if paused or model.game_over:
        overlay=pygame.Surface((WIDTH,HEIGHT),pygame.SRCALPHA)
        overlay.fill((6,10,20,200))
        screen.blit(overlay,(0,0))
        heading="GAME OVER" if model.game_over else "PAUSED"
        message=f"Score: {model.coins:,}   |   Press R to restart" if model.game_over else "Press P to resume"
        for text,font,y,color in [(heading,big,HEIGHT//2-48,WHITE),(message,normal,HEIGHT//2+18,MUTED)]:
            label=font.render(text,True,color)
            screen.blit(label,(WIDTH//2-label.get_width()//2,y))


def main(max_frames=None, screenshot=None):
    pygame.init()
    try:
        screen=pygame.display.set_mode((WIDTH,HEIGHT))
        pygame.display.set_caption("2D Shooting Game")
        clock=pygame.time.Clock()
        art={
            "player":asset("player.png",(150,150),lambda s:ship(s,CYAN)),
            "enemy":asset("enemy.png",(100,100),lambda s:pygame.transform.rotate(ship(s,CORAL),180)),
            "army":asset("army.png",(100,100),lambda s:ship(s,GREEN,True)),
            "background":asset("background.png",(WIDTH,HEIGHT),background,True),
            "heart":asset("heart.png",(40,40),heart),
            "coin":asset("coin.png",(40,40),coin),
        }
        sound=load_sound()
        fonts=tuple(pygame.font.Font(None,size) for size in (23,34,64))
        model=Game()
        model.enemies.append(model.spawn_enemy())
        model.enemies[0].y=90
        paused=False
        running=True
        accumulator=0
        frames=0
        while running:
            elapsed=min(clock.tick(60)/1000,0.1)
            for event in pygame.event.get():
                if event.type==pygame.QUIT or (event.type==pygame.KEYDOWN and event.key==pygame.K_ESCAPE):
                    running=False
                elif event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_p and not model.game_over:
                        paused=not paused
                        accumulator=0
                    elif event.key==pygame.K_r and model.game_over:
                        model=Game()
                        model.enemies.append(model.spawn_enemy())
                        model.enemies[0].y=90
                        accumulator=0
                    elif event.key in (pygame.K_PLUS,pygame.K_EQUALS,pygame.K_KP_PLUS):
                        model.adjust_difficulty(1)
                    elif event.key in (pygame.K_MINUS,pygame.K_KP_MINUS):
                        model.adjust_difficulty(-1)
            if not running:
                break
            if not paused and not model.game_over:
                keys=pygame.key.get_pressed()
                direction=int(keys[pygame.K_RIGHT] or keys[pygame.K_d])-int(keys[pygame.K_LEFT] or keys[pygame.K_a])
                accumulator+=elapsed
                while accumulator>=STEP:
                    if model.step(STEP,direction,keys[pygame.K_SPACE]) and sound:
                        sound.play()
                    accumulator-=STEP
            else:
                accumulator=0
            draw(screen,model,art,fonts,paused)
            pygame.display.flip()
            frames+=1
            if max_frames is not None and frames>=max_frames:
                if screenshot:
                    pygame.image.save(screen,str(screenshot))
                break
    finally:
        pygame.quit()


if __name__=="__main__":
    main()
