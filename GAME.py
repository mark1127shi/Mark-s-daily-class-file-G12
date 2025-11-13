import pygame, os, sys
from random import choice
pygame.init()
SCREEN_W, SCREEN_H = 1280, 720
WORLD_W, WORLD_H = 5000, SCREEN_H
FPS = 60
screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
pygame.display.set_caption("Silksong")
clock = pygame.time.Clock()
FONT = pygame.font.SysFont(None, 24)
ASSET_DIR = "assets"
os.makedirs(ASSET_DIR, exist_ok=True)

from Patch import load_img


PLAYER_IMG = load_img("player.png", (64,64))
NPC1_IMG = load_img("npc1.png", (48,48))
NPC2_IMG = load_img("npc2.png", (48,48))
BOSS_IMG = load_img("boss.png", (220,220))
SLASH_IMG = load_img("sword_slash.png", (160,48))
BG_IMG = load_img("background.png", (WORLD_W, WORLD_H))
if BG_IMG.get_size() != (WORLD_W, WORLD_H):
    BG_IMG = pygame.transform.scale(BG_IMG, (WORLD_W, WORLD_H))
PLATFORM_IMG = load_img("platform.png", (200,28))
WHITE = (255,255,255)
BLACK = (0,0,0)
GRAVITY = 0.8
class Camera:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.fixed = False
    def update(self, target_rect):
        if self.fixed:
            return
        self.x = target_rect.centerx - SCREEN_W//2
        self.y = target_rect.centery - SCREEN_H//2
        self.x = max(0, min(self.x, WORLD_W - SCREEN_W))
        self.y = max(0, min(self.y, WORLD_H - SCREEN_H))
    def apply(self, rect):
        return rect.move(-self.x, -self.y)
camera = Camera()
class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, w, h, move_type=None, range_px=0, speed=0):
        super().__init__()
        self.image = pygame.transform.scale(PLATFORM_IMG, (w,h))
        self.rect = self.image.get_rect(topleft=(x,y))
        self.base_x = x
        self.base_y = y
        self.move_type = move_type
        self.range = range_px
        self.speed = speed
        self.dir = 1
        self.dx = 0
        self.dy = 0
    def update(self):
        self.dx = self.dy = 0
        if self.move_type=="horizontal" and self.range>0:
            m = int(self.speed*self.dir)
            self.rect.x+=m; self.dx=m
            if abs(self.rect.x-self.base_x)>=self.range: self.dir*=-1
        elif self.move_type=="vertical" and self.range>0:
            m = int(self.speed*self.dir)
            self.rect.y+=m; self.dy=m
            if abs(self.rect.y-self.base_y)>=self.range: self.dir*=-1
class Slash:
    def __init__(self, surf, cx, cy, frames=12):
        self.surf = surf
        self.rect = surf.get_rect(center=(cx,cy))
        self.t = frames
    def update(self):
        self.t -= 1
    def alive(self):
        return self.t > 0
class DeathFlash:
    def __init__(self, center, frames=10, max_radius=60):
        self.center = center
        self.t = frames
        self.max = max_radius
    def update(self):
        self.t -= 1
    def alive(self):
        return self.t > 0
    def draw(self, surf, cam):
        k = max(0,self.t)
        alpha = int(200*(k/10))
        r = max(1,int(self.max*(1-k/10)))
        s = pygame.Surface((r*2,r*2), pygame.SRCALPHA)
        pygame.draw.circle(s,(255,255,255), (r,r), r)
        s.set_alpha(alpha)
        rect = s.get_rect(center=self.center)
        surf.blit(s, cam.apply(rect))
class HollowKnightAttackEffect:
    def __init__(self, rect, effect_type="melee", frames=10):
        self.rect = rect
        self.effect_type = effect_type
        self.timer = frames
        self.max_frames = frames
        self.particles = []
        if effect_type == "melee":
            for i in range(6):
                angle = choice([-45, 0, 45, 90, 135, 180])
                distance = choice([10, 15, 20])
                size = choice([1, 2])
                self.particles.append({
                    'x': rect.centerx,
                    'y': rect.centery,
                    'ax': angle,
                    'dist': distance,
                    'life': frames,
                    'size': size,
                })
    def update(self):
        self.timer -= 1
        for p in self.particles:
            if p['life'] > 0:
                k = 1 - (p['life'] / self.max_frames)
                vx = pygame.math.Vector2(1, 0).rotate(p['ax']).x
                vy = pygame.math.Vector2(1, 0).rotate(p['ax']).y
                p['x'] = self.rect.centerx + vx * p['dist'] * k
                p['y'] = self.rect.centery + vy * p['dist'] * k
                p['life'] -= 1
    def alive(self):
        return self.timer > 0
    def draw(self, surf, cam):
        for p in self.particles:
            if p['life'] > 0:
                rect = pygame.Rect(p['x']-p['size'], p['y']-p['size'], p['size']*2, p['size']*2)
                pygame.draw.rect(surf, (220,230,255), cam.apply(rect))
class HollowKnightBossEffect:
    def __init__(self, rect, effect_type="dash", frames=12):
        self.rect = rect
        self.type = effect_type
        self.t = frames
        self.max = frames
        self.trails = []
        self.glow = 0
        if self.type=="dash":
            for i in range(3):
                self.trails.append({'rect':pygame.Rect(rect.x-i*10,rect.y,rect.width,rect.height), 'life':frames-i*3})
        elif self.type=="slam":
            self.shock = [{'r':30,'life':frames},{'r':55,'life':frames-4}]
        elif self.type=="projectile":
            self.size = 4
    def update(self):
        self.t -= 1
        self.glow = (self.glow + 0.3) % 6.28
        if self.type=="slam":
            for s in self.shock:
                s['life']-=1
                s['r']+=3
    def alive(self):
        return self.t > 0
    def draw(self, surf, cam):
        if self.type=="dash":
            for tr in self.trails:
                if tr['life']>0:
                    s = pygame.Surface((tr['rect'].width,tr['rect'].height),pygame.SRCALPHA)
                    pygame.draw.ellipse(s,(180,200,255,int(150*(tr['life']/self.max))),(0,0,tr['rect'].width,tr['rect'].height))
                    surf.blit(s, cam.apply(tr['rect']))
        elif self.type=="slam":
            cx,cy = self.rect.centerx,self.rect.bottom
            for s in self.shock:
                if s['life']>0:
                    surf_rect = pygame.Rect(cx-s['r'], cy-s['r'], s['r']*2, s['r'])
                    pygame.draw.arc(surf,(255,255,255,int(180*(s['life']/self.max))),
                                    cam.apply(surf_rect),0,3.14,2)
        elif self.type=="projectile":
            cx,cy = self.rect.centerx,self.rect.centery
            glow = 2 + abs(pygame.math.Vector2(1, 0).rotate(self.glow*57.3).x)
            core = pygame.Rect(cx-self.size,cy-self.size,self.size*2,self.size*2)
            glowrect = pygame.Rect(cx-self.size-glow,cy-self.size-glow,(self.size+glow)*2,(self.size+glow)*2)
            pygame.draw.rect(surf,(255,255,255),cam.apply(core))
            pygame.draw.rect(surf,(200,220,255),cam.apply(glowrect),1)
class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.base = PLAYER_IMG
        self.image = self.base
        self.rect = self.image.get_rect(midbottom=(x,y))
        self.vx = 0
        self.vy = 0
        self.speed = 6
        self.jump = -18
        self.on_ground = False
        self.floor = None
        self.hp = 5
        self.score = 0
        self.slash_cd = 0
        self.atk_time = 12
        self.atk_w = 80
        self.atk_h = 32
        self.inv = 0
        self.face = 1
        self.slash_list = []
    def handle_input(self, keys):
        self.vx = 0
        if keys[pygame.K_LEFT]: self.vx=-self.speed; self.face=-1
        if keys[pygame.K_RIGHT]: self.vx=self.speed; self.face=1
        if keys[pygame.K_z] and self.on_ground:
            self.vy = self.jump
            self.on_ground = False
            self.floor = None
    def atk_rect(self):
        ox = 20*self.face
        oy = -10
        return pygame.Rect(
            self.rect.centerx+ox-self.atk_w//2,
            self.rect.centery+oy-self.atk_h//2,
            self.atk_w, self.atk_h
        )
    def update(self, plats, atk):
        if self.slash_cd>0: self.slash_cd-=1
        if self.inv>0: self.inv-=1
        self.rect.x += int(self.vx)
        hits = pygame.sprite.spritecollide(self, plats, False)
        for p in hits:
            if self.vx > 0: self.rect.right = p.rect.left
            elif self.vx < 0: self.rect.left = p.rect.right
        self.vy += GRAVITY
        if self.vy > 24: self.vy = 24
        self.rect.y += int(self.vy)
        self.on_ground = False
        self.floor = None
        hits = pygame.sprite.spritecollide(self, plats, False)
        for p in hits:
            if self.vy >= 0 and self.rect.bottom <= p.rect.top+12:
                self.rect.bottom = p.rect.top
                self.vy = 0
                self.on_ground = True
                self.floor = p
            elif self.vy < 0:
                self.rect.top = p.rect.bottom
                self.vy = 0
        if self.floor:
            if abs(self.rect.bottom-self.floor.rect.top)<=12:
                self.rect.x += self.floor.dx
                self.rect.y += self.floor.dy
            else:
                self.floor=None
                self.on_ground=False
        if self.rect.left < 0: self.rect.left = 0
        if self.rect.right > WORLD_W: self.rect.right = WORLD_W
        if self.rect.top > WORLD_H+300:
            self.hp -= 1
            self.rect.midbottom = (max(160,min(self.rect.centerx,WORLD_W-160)), WORLD_H-120)
            self.vy = 0
        hit = False
        if atk and self.slash_cd==0:
            self.slash_cd = self.atk_time
            hit = True
            cx = self.rect.centerx + 75*self.face
            cy = self.rect.centery + 20
            surf = SLASH_IMG
            if self.face==-1:
                surf = pygame.transform.flip(surf, True, False)
            self.slash_list.append(Slash(surf, cx, cy, self.atk_time))
        for s in self.slash_list[:]:
            s.update()
            if not s.alive():
                self.slash_list.remove(s)
        return hit
    def draw(self, surf, cam):
        img = self.base
        if self.face==-1:
            img = pygame.transform.flip(self.base, True, False)
        surf.blit(img, cam.apply(self.rect))
        for s in self.slash_list:
            surf.blit(s.surf, cam.apply(s.rect))
    def hurt(self, dmg):
        if self.inv<=0:
            self.hp -= dmg
            self.inv = 60
            self.rect.x += (-40 if self.face==1 else 40)
class NPC(pygame.sprite.Sprite):
    def __init__(self, x, y, image, hp, score, left, right, speed=1.4, can_attack=False, npc_type=1):
        super().__init__()
        self.base = image
        self.image = self.base
        self.rect = self.image.get_rect(midbottom=(x,y))
        self.hp = hp
        self.score = score
        self.left = left
        self.right = right
        self.spd = speed
        self.dir = 1
        self.can_attack = can_attack
        self.cd = 0
        self.fx = []
        self.type = npc_type
    def update(self, plats, player):
        self.rect.x += int(self.spd*self.dir)
        body = self.rect.inflate(10, 4)
        if body.colliderect(player.rect) and player.inv <= 0:
            player.hurt(1)
        if self.rect.centerx < self.left: self.rect.centerx=self.left; self.dir=1
        if self.rect.centerx > self.right: self.rect.centerx=self.right; self.dir=-1
        if (self.type==1 and self.dir==-1) or (self.type==2 and self.dir==1):
            self.image = pygame.transform.flip(self.base, True, False)
        else:
            self.image = self.base
        px = self.rect.centerx + (self.rect.width//2+6)*self.dir
        probe = pygame.Rect(px-4, self.rect.bottom+1, 8,6)
        if not any(probe.colliderect(p.rect) for p in plats):
            self.dir *= -1
        self.rect.y += 4
        hits = pygame.sprite.spritecollide(self, plats, False)
        if hits: self.rect.bottom = hits[0].rect.top
        else: self.rect.y -= 4
        if self.can_attack and self.cd<=0:
            if abs(self.rect.centerx-player.rect.centerx)<100:
                r = pygame.Rect(self.rect.centerx+20*self.dir-30, self.rect.centery-12, 60,24)
                self.fx.append(HollowKnightAttackEffect(r,"melee",12))
                if r.colliderect(player.rect):
                    player.hurt(1)
                self.cd = 60
        if self.cd>0: self.cd-=1
        for a in self.fx[:]:
            a.update()
            if not a.alive():
                self.fx.remove(a)
    def draw_fx(self, surf, cam):
        for a in self.fx:
            a.draw(surf, cam)
    def hurt(self, dmg):
        self.hp -= dmg
class Boss(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = BOSS_IMG
        self.rect = self.image.get_rect(midbottom=(x,y))
        self.hp = 20
        self.state = "idle"
        self.t = 0
        self.vx = 0
        self.vy = 0
        self.fx = []
        self.fx_proj = []
    def update(self, plats, player, bullets):
        self.t -= 1
        for e in self.fx[:]:
            e.update()
            if not e.alive(): self.fx.remove(e)
        for e in self.fx_proj[:]:
            e.update()
            if not e.alive(): self.fx_proj.remove(e)
        if self.state=="idle":
            if self.t<=0:
                self.state = choice(["dash","jump_slam","throw"])
                self.t = 80
                if self.state=="dash":
                    self.vx = 18 if player.rect.centerx>self.rect.centerx else -18
                elif self.state=="jump_slam":
                    self.vy = -18
                elif self.state=="throw":
                    self.t = 60
        elif self.state=="dash":
            self.rect.x += self.vx
            box = pygame.Rect(self.rect.centerx-60, self.rect.centery-30,120,60)
            self.fx.append(HollowKnightBossEffect(box,"dash",8))
            if self.rect.colliderect(player.rect):
                player.hurt(1)
                self.state="idle"; self.t=60
            if self.rect.left < WORLD_W-1200 or self.rect.right>WORLD_W-100:
                self.state="idle"; self.t=40
        elif self.state=="jump_slam":
            self.vy+=GRAVITY
            self.rect.y+=self.vy
            if self.vy>0:
                hit = pygame.sprite.spritecollide(self, plats, False)
                if hit:
                    box = pygame.Rect(self.rect.centerx-180, self.rect.bottom,360,40)
                    self.fx.append(HollowKnightBossEffect(box,"slam",15))
                    if box.colliderect(player.rect):
                        player.hurt(1)
                    self.state="idle"; self.t=80; self.vy=0
        elif self.state=="throw":
            if self.t%20==0:
                r = pygame.Rect(self.rect.centerx-6, self.rect.centery-6,12,12)
                bullets.append({"rect":r, "vx": (10 if player.rect.centerx>self.rect.centerx else -10)})
                self.fx_proj.append(HollowKnightBossEffect(r,"projectile",60))
            if self.t<=0:
                self.state="idle"; self.t=60
    def draw_fx(self, surf, cam):
        for e in self.fx:
            e.draw(surf, cam)
        for e in self.fx_proj:
            e.draw(surf, cam)
plats = pygame.sprite.Group()
npc_list = pygame.sprite.Group()
bullets = []
BOSS = Boss(WORLD_W-360, WORLD_H-40)
death_flash = []
BASE = None
def build_world():
    global plats, npc_list, bullets, death_flash, BASE, BOSS
    plats.empty()
    npc_list.empty()
    bullets = []
    death_flash = []
    BASE = Platform(0, WORLD_H-40, WORLD_W,40)
    plats.add(BASE)
    shape = [
        (160,WORLD_H-180,260,28),
        (520,WORLD_H-240,220,28),
        (900,WORLD_H-320,200,28),
        (1260,WORLD_H-260,220,28),
        (1680,WORLD_H-300,240,28),
        (2120,WORLD_H-220,180,28),
        (2580,WORLD_H-280,220,28),
        (3080,WORLD_H-340,200,28),
        (3600,WORLD_H-240,240,28),
        (4100,WORLD_H-300,260,28),
        (4600,WORLD_H-260,220,28),
    ]
    for x,y,w,h in shape:
        plats.add(Platform(x,y,w,h))
    plats.add(Platform(1100,WORLD_H-120,160,28,"horizontal",320,2))
    plats.add(Platform(2000,WORLD_H-420,160,28,"vertical",120,1.6))
    plats.add(Platform(2440,WORLD_H-180,160,28,"horizontal",240,2))
    npc_list.add(NPC(230,WORLD_H-180,NPC1_IMG.copy(),2,2,200,380,1.4,False,1))
    npc_list.add(NPC(540,WORLD_H-240,NPC1_IMG.copy(),2,2,480,700,1.6,False,1))
    npc_list.add(NPC(930,WORLD_H-320,NPC2_IMG.copy(),3,3,880,1060,1.2,True,2))
    npc_list.add(NPC(2600,WORLD_H-280,NPC2_IMG.copy(),3,3,2540,2800,1.1,True,2))
    BOSS.rect.midbottom = (WORLD_W-360, WORLD_H-40)
    BOSS.hp = 20
build_world()
def draw_hud(p):
    pygame.draw.rect(screen,(230,230,230),(8,8,260,60))
    for i in range(p.hp):
        pygame.draw.rect(screen,(200,40,40),(16+i*34,16,28,18))
    screen.blit(FONT.render(f"Score: {p.score}", True, (20,20,20)), (16, 40))
player = Player(160,WORLD_H-120)
camera.fixed = False
boss_mode = False
win = False
dead = False
TRIGGER = WORLD_W-1100
def reset():
    global player, boss_mode, win, dead
    player = Player(160,WORLD_H-120)
    boss_mode = False
    win = False
    dead = False
    camera.fixed = False
    build_world()

def game_loop():
    global win, dead, boss_mode
    running = True
    while running:
        dt = clock.tick(FPS)
        keys = pygame.key.get_pressed()
        atk = keys[pygame.K_x]
        for e in pygame.event.get():
            if e.type == pygame.QUIT: running = False
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE: running = False
                if e.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_r) and (win or dead):
                    reset()
        if not win and not dead:
            for p in plats: p.update()
            for n in list(npc_list):
                n.update(plats, player)
                if n.hp <= 0:
                    death_flash.append(DeathFlash(n.rect.center, 12, 48))
                    player.score += n.score
                    n.kill()
            player.handle_input(keys)
            did = player.update(plats, atk)
            if did:
                a = player.atk_rect()
                for n in npc_list:
                    if a.colliderect(n.rect):
                        n.hurt(1)
                        n.rect.x += (-24 if player.face == -1 else 24)
                if boss_mode and a.colliderect(BOSS.rect):
                    BOSS.hp -= 1
            for b in bullets[:]:
                b["rect"].x += b["vx"]
                if b["rect"].colliderect(player.rect):
                    player.hurt(1)
                    bullets.remove(b)
                elif b["rect"].x < 0 or b["rect"].x > WORLD_W:
                    bullets.remove(b)
            if boss_mode:
                BOSS.update(plats, player, bullets)
                if BOSS.hp <= 0:
                    death_flash.append(DeathFlash(BOSS.rect.center, 18, 140))
                    win = True
            elif player.rect.centerx >= TRIGGER:
                boss_mode = True
                camera.fixed = True
                camera.x = WORLD_W - 1200
                for p in list(plats):
                    if p is not BASE and p.rect.right >= WORLD_W - 1200:
                        plats.remove(p)
                player.rect.midbottom = (WORLD_W - 1100, WORLD_H - 40)
                BOSS.rect.midbottom = (WORLD_W - 400, WORLD_H - 40)
            if player.hp <= 0:
                dead = True
            if not camera.fixed:
                camera.update(player.rect)
        screen.blit(BG_IMG, (-camera.x, -camera.y))
        for p in plats:
            screen.blit(p.image, camera.apply(p.rect))
        for n in npc_list:
            screen.blit(n.image, camera.apply(n.rect))
            n.draw_fx(screen, camera)
        for b in bullets:
            pygame.draw.rect(screen, (220, 180, 60), camera.apply(b["rect"]))
        if boss_mode or (win and BOSS.hp <= 0):
            screen.blit(BOSS.image, camera.apply(BOSS.rect))
            BOSS.draw_fx(screen, camera)
        player.draw(screen, camera)
        for fx in death_flash[:]:
            fx.draw(screen, camera)
            fx.update()
            if not fx.alive(): death_flash.remove(fx)
        draw_hud(player)
        if boss_mode:
            bw = 520;
            bh = 18
            x = SCREEN_W // 2 - bw // 2
            y = 10
            pygame.draw.rect(screen, (50, 50, 50), (x - 2, y - 2, bw + 4, bh + 4))
            pygame.draw.rect(screen, (180, 40, 40), (x, y, int(bw * (BOSS.hp / 20)), bh))
            screen.blit(FONT.render("BOSS", True, WHITE), (x + bw // 2 - 20, y - 22))
        if dead:
            t = FONT.render("YOU DIED - ENTER/SPACE/R", True, (240, 40, 40))
            screen.blit(t, (SCREEN_W // 2 - t.get_width() // 2, SCREEN_H // 2))
        if win:
            t = FONT.render("YOU WIN! ENTER/SPACE/R", True, (40, 200, 40))
            screen.blit(t, (SCREEN_W // 2 - t.get_width() // 2, SCREEN_H // 2))
        pygame.display.flip()
    pygame.quit()
    sys.exit()
