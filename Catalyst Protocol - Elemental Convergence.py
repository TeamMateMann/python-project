import pygame, sys, random, math
pygame.init()

# ============================================== Settings (Config)
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Catalyst Protocol: Elemental Convergence")
clock = pygame.time.Clock()
BigFont = pygame.font.Font('mainfont.otf', 60)
MediumFontSmall = pygame.font.SysFont('segoeui', 30, bold=True)
MediumFontBig = pygame.font.SysFont('segoeui', 40, bold=True)
SmallFont = pygame.font.SysFont('segoeui', 20, bold=True)
LevelFont = pygame.font.Font('mainfont.otf', 55)

# ============================================== Colors
WarnaElemen = {
    "fire": (255, 32, 7),
    "water": (79, 99, 214),
    "electric": (189, 47, 240),
    "nature": (101, 243, 58)}
Black = (12, 14, 28)
White = (255, 255, 255)
Gray = (164, 166, 163)

# ============================================== Combat System (Multiplier)
def Multiplier(player, enemy):
    if player == "fire" and enemy == "nature":
        return 2
    elif player == "nature" and enemy == "electric":
        return 2
    elif player == "electric" and enemy == "water":
        return 2
    elif player == "water" and enemy == "fire":
        return 2
    elif player == enemy:
        return 1
    else:
        return 0.5

# ============================================== Reaction System
ReactionOutput = {
    ("fire", "nature"): "Burning",
    ("nature", "electric"): "Overgrowth",
    ("electric", "water"): "Electro-Charged",
    ("water", "fire"): "Vaporize"}

# ============================================== Upgrade Systems
UpgradeList = {
    "Combat Buffs": [
        {"name": "Rapid Protocol", "desc": "Increase ATK speed by (1.2x, 1.5x, 2x)", "max": 3},
        {"name": "Elemental Exploit", "desc": "Increase damage against countered enemies by (1.25x, 1.5x, 2x)", "max": 3},
        {"name": "Multi-Core Output", "desc": "Unleash more bullets to the enemy (2, 3, 4)", "max": 3},
        {"name": "Toxic Field", "desc": "Create a poison aura that deals (2, 3, 5) damage per second", "max": 3},
        {"name": "Overcharged Rounds", "desc": "Bigger projectile size (1.5x, 2x, 3x)", "max": 3},
    ],
    "Core Enhancements": [
        {"name": "Reinforced Core", "desc": "Increase max HP to (125, 150, 200)", "max": 3},
        {"name": "Kinetic Dampener", "desc": "Reduce incoming damage to (90%, 85%, 75%) of its attack", "max": 3},
        {"name": "Mobility Boost", "desc": "Increase Movement SPD by (1.2x, 1.5x, 1.75x)", "max": 3},
        {"name": "Data Assimilation", "desc": "Increase EXP gained (1.25x, 1.5x, 2x) from killing enemies", "max": 3},
        {"name": "Auto-Repair System", "desc": "Regenerate (1, 2, 4) HP per 2 seconds", "max": 3},
    ],
    "Field Anomalies": [
        {"name": "Vital Surge", "desc": "Spawn heal orbs: Heals you for (15, 20, 30) HP (CD: 30 seconds)", "max": 3},
        {"name": "Barrier Pulse", "desc": "Spawn shield orbs: Shields you for (3s, 8s, 15s) (CD: 30 seconds)", "max": 3},
        {"name": "Area Detonation", "desc": "Spawn AoE orbs: Deal AoE dmg for (5s, 10s, 15s) (CD: 45 seconds)", "max": 3},
        {"name": "Cryo Lock", "desc": "Spawn freeze orbs: Freeze enemies for (2s, 3s, 5s) (CD: 45 seconds)", "max": 3},
        {"name": "Overdrive Catalyst", "desc": "Spawn 2x DMG orbs: Deal increased dmg for (5s, 10s, 20s) (CD: 45 seconds)", "max": 3},
    ]
}

PlayerUpgrades = dict()

def ApplyUpgrades(player):
    player.atkSPD = player.baseAtkSPD
    player.damage = player.baseDamage
    player.maxHP = player.baseHP
    player.projectileCount = 1
    player.projectileSize = 1
    player.elementBoost = 1
    player.dmgReduction = 1
    player.expMultiplier = 1
    player.regen = 0
    player.speedMultiplier = 1

    # =============================================== Rapid Protocol
    level = PlayerUpgrades.get("Rapid Protocol", 0)
    player.atkSPD = int(player.baseAtkSPD / (1 + level * 0.3))
    player.atkSPD = max(5, player.atkSPD)
    
    # =============================================== Elemental Exploit
    level = PlayerUpgrades.get("Elemental Exploit", 0)
    player.elementBoost = [1, 1.25, 1.5, 1.8][level]
    
    # =============================================== Multi-Core Output
    level = PlayerUpgrades.get("Multi-Core Output", 0)
    player.projectileCount = [1, 2, 3, 4][level]
    
    # =============================================== Toxic Field
    level = PlayerUpgrades.get("Toxic Field", 0)
    player.toxicLevel = level
    player.toxicDamage = [0, 2, 3, 5][level]
    player.toxicRadius = 60 + level * 15
    
    # =============================================== Overcharged Rounds
    level = PlayerUpgrades.get("Overcharged Rounds", 0)
    player.projectileSize = [1, 1.5, 2, 3][level]
    
    # =============================================== Reinforced Core
    level = PlayerUpgrades.get("Reinforced Core", 0)
    newMaxHP = [player.baseHP, 125, 150, 200][level]
    if level != player.levelChange:
        oldMaxHP = [player.baseHP, 125, 150, 200][player.levelChange]
        hpIncrease = newMaxHP - oldMaxHP
        player.hp += hpIncrease
        player.levelChange = level
    player.maxHP = newMaxHP
    if player.hp > player.maxHP:
        player.hp = player.maxHP
    
    # =============================================== Kinetic Dampener
    level = PlayerUpgrades.get("Kinetic Dampener", 0)
    player.dmgReduction = [1, 0.9, 0.85, 0.75][level]
    
    # =============================================== Mobility Boost
    level = PlayerUpgrades.get("Mobility Boost", 0)
    player.speedMultiplier = [1, 1.2, 1.5, 1.75][level]
    
    # =============================================== Data Assimilation
    level = PlayerUpgrades.get("Data Assimilation", 0)
    player.expMultiplier = [1, 1.25, 1.5, 2][level]
    
    # =============================================== Auto-Repair System
    level = PlayerUpgrades.get("Auto-Repair System", 0)
    player.regen = [0, 1, 2, 4][level]
    
    # =============================================== Vital Surge
    player.healOrbLevel = PlayerUpgrades.get("Vital Surge", 0)
    
    # =============================================== Barrier Pulse
    player.shieldOrbLevel = PlayerUpgrades.get("Barrier Pulse", 0)
    
    # =============================================== Area Detonation
    player.areaOrbLevel = PlayerUpgrades.get("Area Detonation", 0)
    
    # =============================================== Cryo Lock
    player.freezeOrbLevel = PlayerUpgrades.get("Cryo Lock", 0)
    
    # =============================================== Overdrive Catalyst
    player.overdriveLevel = PlayerUpgrades.get("Overdrive Catalyst", 0)
    
# ============================================== Menu Animation
MenuParticles = list()
for i in range(50):
    MenuParticles.append([random.randint(0, 800), random.randint(0, 600), random.uniform(-0.5, 0.5), random.uniform(-0.5, 0.5)])

# ============================================== Player
class Player:
    def __init__(self):
        #Attribut dasar.
        self.x, self.y, self.vx, self.vy = 0, 0, 0, 0
        self.acceleration = 0.7
        self.friction = 0.85
        self.baseHP = 100
        self.hp = 100
        self.element = "fire"
        self.baseAtkSPD = 12
        self.timer = 0
        self.baseDamage = 10
        self.dmgCooldown = 0
        self.atkSPD = self.baseAtkSPD
        self.damage = self.baseDamage
        self.maxHP = self.baseHP
        
        #Attribut Power Up.
        self.projectileCount = 1
        self.projectileSize = 1
        self.elementBoost = 1
        self.dmgReduction = 1
        self.burstQueue = 0
        self.expMultiplier = 1
        self.regen = 0
        self.speedMultiplier = 1
        self.toxicLevel = 0
        self.toxicDamage = 0
        self.toxicRadius = 0
        self.toxicTimer = 0
        self.levelChange = 0
        
        #Attribut Khusus Orbs.
        self.healOrbLevel = 0
        self.healOrbTimer = 0
        self.shieldOrbLevel = 0
        self.shieldOrbTimer = 0
        self.shieldTimer = 0
        self.areaOrbLevel = 0
        self.areaOrbTimer = 0
        self.areaZones = list()
        self.freezeTimer = 0
        self.freezeOrbLevel = 0
        self.freezeOrbTimer = 0
        self.damageMultiplier = 1
        self.overdriveTimer = 0
        self.overdriveLevel = 0
        self.overdriveOrbTimer = 0
    
    #Mengatur input keyboard.
    def Input(self):
        keys = pygame.key.get_pressed()
        ax, ay = 0, 0
        if keys[pygame.K_w]:
            ay -= 1
        if keys[pygame.K_a]:
            ax -= 1
        if keys[pygame.K_s]:
            ay += 1
        if keys[pygame.K_d]:
            ax += 1
    
        #Mengatur pergerakan (movement) player.
        self.vx += ax * self.acceleration * self.speedMultiplier
        self.vy += ay * self.acceleration * self.speedMultiplier
        self.vx *= self.friction
        self.vy *= self.friction
        self.x += self.vx
        self.y += self.vy
    
    #Mengatur perubahan elemen via mouse (left click).
    def ChangeElement(self):
        elements = ["fire", "water", "electric", "nature"]
        i = elements.index(self.element)
        self.element = elements[(i + 1) % len(elements)]
    
    #Mengatur cara tembakan player.
    def shoot(self, projectiles):
        self.timer += 1
        if self.timer >= self.atkSPD:
            self.timer = 0
            self.burstQueue = self.projectileCount
        if self.burstQueue > 0:
            mx, my = pygame.mouse.get_pos()
            dx, dy = mx - 400, my - 300
            length = math.hypot(dx, dy)
            if length == 0:
                return
            dx /= length
            dy /= length
            projectiles.append(Projectile(self.x, self.y, dx, dy, self.element, self.damage, self.projectileSize))
            self.burstQueue -= 1
        
    #Menggambar karakter (circle).
    def draw(self, camx, camy):
        pygame.draw.circle(screen, WarnaElemen[self.element], (int(self.x - camx), int(self.y - camy)), 10)
        
# ============================================== Projectile
class Projectile:
    def __init__(self, x, y, dx, dy, element, dmg, sizeRate = 1):
        self.x, self.y = x, y
        self.dx, self.dy = dx, dy
        self.speed = 8
        self.element = element
        self.dmg = dmg
        self.sizeRate = sizeRate
    
    #Update pergerakan sendiri.
    def update(self):
        self.x += self.dx * self.speed
        self.y += self.dy * self.speed
    
    #Menggambar bullet sendiri.
    def draw(self, camx, camy):
        pygame.draw.circle(screen, WarnaElemen[self.element], (int(self.x - camx), int(self.y - camy)), int(4 * self.sizeRate))

# ============================================== Enemies
class Enemy:
    def __init__(self, playerX, playerY):
        self.element = random.choice(["fire", "water", "electric", "nature"])
        
        angle = random.random() * math.pi * 2 #Mengatur angle spawn nya enemy, 2 x pirad = 360 derajat.
        jarak = random.randint(300, 500) #Mengatur jarak spawn enemy, minimal 300 maksimal 500 pixel.
        self.x = playerX + math.cos(angle) * jarak
        self.y = playerY + math.sin(angle) * jarak
        self.hp = 30
        self.speed = 2
        self.size = 10
        self.skillCD = 0
        self.splittable = True #Khusus "nature" enemy
        self.enraged = False #Khusus "fire" enemy

        #Atribut dasar setiap elemen musuh.
        if self.element == "fire":
            self.hp = 20
            self.speed = 3.5
            self.size = 7
        elif self.element == "water":
            self.hp = 45
            self.speed = 1.6
            self.size = 11
        elif self.element == "electric":
            self.hp = 25
            self.speed = 2.3
            self.size = 9
        elif self.element == "nature":
            self.hp = 60
            self.speed = 1.2
            self.size = 13
    
        #Sistem scaling musuh.
        base = min(level, 45)
        self.hp *= 1 + base * 0.06
        self.speed *= 1 + base * 0.008
        self.damage = 1 * (1 + base * 0.04)
        if level > 45:
            extra = level - 45
            self.hp *= 1 + extra * 0.15
            self.damage *= 1 + extra * 0.1
    
    #Mengupdate ability, kecepatan enemy sendiri.
    def update(self, player, Eprojectiles):
        if player.freezeTimer > 0:
            return
        dx, dy = player.x - self.x, player.y - self.y
        length = math.hypot(dx, dy)
        if length != 0:
            dx /= length
            dy /= length
        self.x += dx * self.speed
        self.y += dy * self.speed
        self.skillCD += 1

        #Ability enemy electric (tembak projectile).
        if self.element == "electric":
            if self.skillCD > 60:
                self.skillCD = 0
                Eprojectiles.append(Projectile(self.x, self.y, dx, dy, "electric", 5 + self.damage * 0.5))

        #Ability enemy water (bubble area).
        if self.element == "water":
            if self.skillCD > 120:
                self.skillCD = 0
                Bubbles.append(Bubble(self.x, self.y))

        #Ability enemy nature (regen).
        if self.element == "nature":
            self.hp += min(0.05, 0.025 + level * 0.0015)

        #Ability enemy fire (rage mode).
        if self.element == "fire":
            if self.hp < 10 and not self.enraged:
                self.speed += 0.02 + level * 0.02
                self.enraged = True
    
    #Menggambar enemy sendiri.
    def draw(self, camx, camy):
        pygame.draw.circle(screen, WarnaElemen[self.element], (int(self.x - camx), int(self.y - camy)), self.size)
            
# ============================================== Bubble (Water-Exclusive)
class Bubble:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 18
        self.duration = 180

    #Lama durasi spawn bubble water.
    def update(self):
        self.duration -= 1

    #Menggambar bubble itu sendiri,
    def draw(self, camx, camy):
        pygame.draw.circle(screen, (70, 77, 179), (int(self.x - camx), int(self.y - camy)), self.radius, 3)

# ============================================== Damage Text
class DamageText:
    def __init__(self, x, y, text, color, big = False):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.duration = 40
        self.effectY = -1.5
        
        #Mengatur size damage text, bila angka normal maka kecil, bila terjadi reaction maka besar.
        if big == True:
            self.scale = 1.5
        else:
            self.scale = 1

    #Mengupdate animasi text.
    def update(self):
        self.y += self.effectY
        self.duration -= 1

    #Menggambar damage text itu sendiri.
    def draw(self, camx, camy):
        size = int(20 * self.scale)
        dmgFont = pygame.font.SysFont('segoeui', size, bold=True)
        dmgText = dmgFont.render(self.text, True, self.color)
        screen.blit(dmgText, (self.x - camx, self.y - camy))
        
# ============================================== Button
class Button:
    def __init__(self, x, y, w, h, data, category):
        self.rect = pygame.Rect(x, y, w, h)
        self.data = data
        self.category = category

    #Menggambar button-button.
    def draw(self, PlayerUpgrades):
        mouse = pygame.mouse.get_pos()
        hovered = self.rect.collidepoint(mouse)
        Name = self.data["name"]
        Level = PlayerUpgrades.get(Name, 0)
        MaxLevel = self.data["max"]

        #Pengaturan warna state button.
        if Level >= MaxLevel:
            color = (44, 48, 56)
        elif hovered:
            color = (141, 144, 150)
        else:
            color = (63, 73, 94)

        pygame.draw.rect(screen, color, self.rect, border_radius = 10)
        
        #Menuliskan kata-kata di dalam button nya.
        words = Name.split(" ")
        words.append(f"({Level}/{MaxLevel})")
        LineHeight = 25
        TotalHeight = len(words) * LineHeight
        yBegin = self.rect.y + (self.rect.height - TotalHeight) // 2
        i = 0
        for word in (words):
            textContent = SmallFont.render(word, True, White)
            textX = self.rect.x + (self.rect.width - textContent.get_width()) // 2
            textY = yBegin + i * LineHeight
            screen.blit(textContent, (textX, textY))
            i += 1
        return hovered

    #Mengetahui bila button diclick.
    def clicked(self, pos, PlayerUpgrades):
        if not self.rect.collidepoint(pos):
            return False

        Name = self.data["name"]
        if PlayerUpgrades.get(Name, 0) >= self.data["max"]:
            return False

        return True

# ============================================== Effect
class Effect:
    def __init__(self, x, y, color):
        #Spawn effect (partikel) ketika mengenai musuh.
        self.particles = list()
        for i in range(10):
            angle = random.random() * math.pi * 2
            speed = random.uniform(1, 3)
            self.particles.append([x, y, math.cos(angle) * speed, math.sin(angle) * speed, 20])
        self.color = color

    #Mengupdate pergerakan, durasi efek itu bertahan.
    def update(self):
        for particle in self.particles:
            particle[0] += particle[2] #Sumbu X
            particle[1] += particle[3] #Sumbu Y
            particle[4] -= 1 #Durasi (life) dari efek tersebut.

    #Menggambar efek partikel itu sendiri.
    def draw(self, camx, camy):
        for particle in self.particles:
            if particle[4] > 0:
                pygame.draw.circle(screen, self.color, (int(particle[0] - camx), int(particle[1] - camy)), 2)
                
# ============================================== Orbs
class Orb:
    def __init__(self, x, y, radius = 10, duration = 600):
        self.x = x
        self.y = y
        self.radius = radius
        self.duration = duration

    #Mengupdate durasi spawn orb.
    def update(self):
        self.duration -= 1

    #Menggambar orb sesuai jenisnya.
    def draw(self, camx, camy, color):
        pygame.draw.circle(screen, color, (int(self.x - camx), int(self.y - camy)), self.radius)

    #Efek ketika dipick-up player.
    def pickUpEffect(self, player):
        pass

#Heal Orb.
class HealOrb(Orb):
    def __init__(self, x, y, amount):
        super().__init__(x, y)
        self.amount = amount

    def draw(self, camx, camy):
        super().draw(camx, camy, (68, 212, 120))

    def pickUpEffect(self, player):
        player.hp += self.amount
        Effects.append(Effect(self.x, self.y, (68, 212, 120)))
        DamageTexts.append(DamageText(self.x, self.y, f"+{int(self.amount)}", (68, 212, 120), True))

#Shield Orb.
class ShieldOrb(Orb):
    def __init__(self, x, y, shieldDuration):
        super().__init__(x, y)
        self.shieldDuration = shieldDuration

    def draw(self, camx, camy):
        super().draw(camx, camy, (60, 194, 207))

    def pickUpEffect(self, player):
        player.shieldTimer = self.shieldDuration * 60
        Effects.append(Effect(self.x, self.y, (60, 194, 207)))
        DamageTexts.append(DamageText(self.x, self.y, "Immune", (60, 194, 207), True))

#Area Detonation Orb.
class AreaOrb(Orb):
    def __init__(self, x, y, level):
        super().__init__(x, y)
        self.level = level

    def draw(self, camx, camy):
        super().draw(camx, camy, (242, 128, 46))

    def pickUpEffect(self, player):
        duration = [0, 5, 10, 15][self.level]
        damage = [0, 2, 3, 5][self.level]
        radius = [0, 80, 100, 120][self.level]
        player.areaZones.append(AreaZone(self.x, self.y, duration, damage, radius))
        Effects.append(Effect(self.x, self.y, (242, 128, 46)))
        DamageTexts.append(DamageText(self.x, self.y, "BOOM", (242, 128, 46), True))

#Cryo (Freeze) Orb.
class CryoOrb(Orb):
    def __init__(self, x, y, level):
        super().__init__(x, y)
        self.level = level

    def draw(self, camx, camy):
        super().draw(camx, camy, (190, 237, 224))

    def pickUpEffect(self, player):
        duration = [0, 2, 3, 5][self.level]
        player.freezeTimer = duration * 60
        Effects.append(Effect(self.x, self.y, (190, 237, 224)))
        DamageTexts.append(DamageText(self.x, self.y, "Frozen", (190, 237, 224), True))
        
#2x damage Orb.
class OverdriveOrb(Orb):
    def __init__(self, x, y, level):
        super().__init__(x, y)
        self.level = level

    def draw(self, camx, camy):
        super().draw(camx, camy, (245, 166, 230))

    def pickUpEffect(self, player):
        duration = [0, 5, 10, 20][self.level]
        player.overdriveTimer = duration * 60
        player.damageMultiplier = 2
        Effects.append(Effect(self.x, self.y, (245, 166, 230)))
        DamageTexts.append(DamageText(self.x, self.y, "2X Damage", (245, 166, 230), True))

# ============================================== Area Orbs-Exclusive (Area Zone)
class AreaZone:
    def __init__(self, x, y, duration, damage, radius):
        self.x = x
        self.y = y
        self.duration = duration * 60
        self.damage = damage
        self.radius = radius
        self.tick = 0

    #Mengupdate area dari efek area orb itu sendiri.
    def update(self, enemies):
        self.tick += 1
        self.duration -= 1
        if self.tick >= 30:
            self.tick = 0
            for enemy in enemies:
                if math.hypot(self.x - enemy.x, self.y - enemy.y) < self.radius:
                    enemy.hp -= self.damage
                    DamageTexts.append(DamageText(enemy.x, enemy.y, str(int(self.damage)), (242, 128, 46)))

    #Menggambar efek aerial.
    def draw(self, camx, camy):
        pygame.draw.circle(screen, (242, 128, 46), (int(self.x - camx), int(self.y - camy)), self.radius, 3)

# ============================================== Game
player = Player()
Projectiles = list()
Eprojectiles = list()
enemies = list()
DamageTexts = list()
Effects = list()
Bubbles = list()
Buttons = list()
Orbs = list()
state = "menu"
exp, level, score, kills = 0, 1, 0, 0
MaxLevel = 46
saved = False
try:
    with open("highscore.txt", "r") as f:
        highscore = int(f.read())
except:
    highscore = 0

# ============================================== Loop
while True:
    screen.fill(Black)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
        #Mekanik klik mouse (level up dan ganti element).
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if state == "levelup":
                for button in Buttons:
                    if button.clicked(event.pos, PlayerUpgrades):
                        Name = button.data["name"]
                        PlayerUpgrades[Name] = PlayerUpgrades.get(Name, 0) + 1
                        state = "playing"
                        break
            elif state == "playing":
                player.ChangeElement()
        
        #State pause/start kembali ketika pencet key ESC.
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE and state == "playing":
                state = "pause"
            elif event.key == pygame.K_ESCAPE and state == "pause":
                state = "playing"
                
    # ============================================== State: Menu (Awal)
    if state == "menu":
        #Animasi partikel kecil di belakang text.
        for particle in MenuParticles:
            particle[0] += particle[2]
            particle[1] += particle[3]
            if particle[0] < 0:
                particle[0] = 800
            if particle[0] > 800:
                particle[0] = 0
            if particle[1] < 0:
                particle[1] = 600
            if particle[1] > 600:
                particle[1] = 0
            pygame.draw.circle(screen, (36, 36, 71), (int(particle[0]), int(particle[1])), 3)
            
        #Penyusunan text di main menu.
        MainText1 = BigFont.render("Catalyst Protocol:", True, White)
        MainText2 = BigFont.render("Elemental Convergence", True, White)
        StartText = MediumFontBig.render("Press SPACE To Start", True, Gray)
        x1 = (800 - MainText1.get_width()) // 2
        x2 = (800 - MainText2.get_width()) // 2
        y1 = 150
        y2 = y1 + 100
        screen.blit(MainText1, (x1, y1))
        screen.blit(MainText2, (x2, y2))
        
        #Fading Animation, khusus teks yang "START".
        time = pygame.time.get_ticks()
        alpha = (math.sin(time * 0.003) + 1) / 2 * 255
        StartText.set_alpha(alpha)
        screen.blit(StartText, ((800 - StartText.get_width())/2, 375))

        if pygame.key.get_pressed()[pygame.K_SPACE]:
            state = "playing"
            
    # ============================================== State: Playing
    elif state == "playing":
        ApplyUpgrades(player)
        player.Input()
        player.shoot(Projectiles)
        
        #Mengurangi damage cooldown.
        if player.dmgCooldown >= 0:
            player.dmgCooldown -= 1
            
        #Chance enemy spawn
        SpawnRate = min(0.06, 0.02 + level * 0.0007)
        maxEnemies = min(150, 60 + level * 2)
        if len(enemies) < maxEnemies:
            if random.random() < SpawnRate:
                enemies.append(Enemy(player.x, player.y))
        
        #"Kamera" selalu ada di pusat player.
        camx = player.x - 400
        camy = player.y - 300
        
        #Update pergerakan projectile.
        for projectile in Projectiles[:]:
            projectile.update()
            if (projectile.x < camx or projectile.x > camx + 800 or projectile.y < camy or projectile.y > camy + 600):
                Projectiles.remove(projectile)
            
        #Update pergerakan projectile musuh.
        for eprojectile in Eprojectiles[:]:
            eprojectile.update()
            if (eprojectile.x < camx or eprojectile.x > camx + 800 or eprojectile.y < camy or eprojectile.y > camy + 600):
                Eprojectiles.remove(eprojectile)
                continue
            if math.hypot(player.x - eprojectile.x, player.y - eprojectile.y) < 10:
                if player.shieldTimer <= 0:
                    player.hp -= 0.5  * player.dmgReduction
                Eprojectiles.remove(eprojectile)
        
        #Menggambar projectile itu sendiri.
        for eprojectile in Eprojectiles:
            eprojectile.draw(camx, camy)
        
        for enemy in enemies[:]:
            enemy.update(player, Eprojectiles)
            
            #Power up "Toxic Level" -> damage musuh.
            if player.toxicLevel > 0:
                player.toxicTimer += 1
                if player.toxicTimer >= 45:
                    player.toxicTimer = 0
                    length = math.hypot(player.x - enemy.x, player.y - enemy.y)
                    if length < player.toxicRadius:
                        enemy.hp -= player.toxicDamage
                        DamageTexts.append(DamageText(enemy.x, enemy.y, str(int(player.toxicDamage)), (214, 206, 92)))
           
            #Jika player kena enemy.
            if math.hypot(player.x - enemy.x, player.y - enemy.y) < (10 + enemy.size):
                if player.dmgCooldown <= 0:
                    if player.shieldTimer <= 0:
                        player.hp -= enemy.damage  * player.dmgReduction
                    player.dmgCooldown = 20
            
            #Mekanisme ketika peluru mengenai musuh.
            for projectile in Projectiles[:]:
                radius = 4 * projectile.sizeRate
                if math.hypot(projectile.x - enemy.x, projectile.y - enemy.y) < enemy.size + radius:
                    scale = Multiplier(projectile.element, enemy.element)
                    if scale > 1:
                        scale *= player.elementBoost
                    damage = projectile.dmg * scale * player.damageMultiplier
                    enemy.hp -= damage

                    #Jika tidak terjadi reaksi (counterplay):
                    dmgText = str(int(damage))
                    color = WarnaElemen[projectile.element]
                    big = False

                    #Jika terjadi reaksi (counterplay):
                    if (projectile.element, enemy.element) in ReactionOutput:
                        dmgText = ReactionOutput[(projectile.element, enemy.element)]
                        big = True
                        Effects.append(Effect(enemy.x, enemy.y, color))
                    DamageTexts.append(DamageText(enemy.x, enemy.y, dmgText, color, big))
                    Projectiles.remove(projectile)
            
            #Kill musuh -> dapat EXP.
            if enemy.hp <= 0:
                if level >= MaxLevel:
                    score += int(10 * (1 + (level - MaxLevel) * 0.3))
                else:
                    score += 10
                    exp += 8 * player.expMultiplier
                kills += 1
                
                #Kasus khusus elemen nature -> bisa spawn enemy "nature-baby" lebih kecil (2).
                if enemy.element == "nature" and enemy.splittable == True:
                    for i in range(2):
                        baby = Enemy(player.x, player.y)
                        baby.element = "nature"
                        baby.hp = 15
                        baby.size = 10
                        baby.speed = 2.5
                        baby.splittable = False
                        baby.x = enemy.x + random.randint(-20, 20)
                        baby.y = enemy.y + random.randint(-20, 20)
                        enemies.append(baby)
                        
                enemies.remove(enemy)
        
        #Update bubble effect (khusus water enemy).
        for bubble in Bubbles[:]:
            bubble.update()
            if math.hypot(player.x - bubble.x, player.y - bubble.y) < 20:
                if player.shieldTimer <= 0:
                    player.hp -= (0.08 + level * 0.006)  * player.dmgReduction
            if bubble.duration <= 0:
                Bubbles.remove(bubble)

        #Update damage text.
        for text in DamageTexts[:]:
            text.update()
            if text.duration <= 0:
                DamageTexts.remove(text)

        #Update effect.
        for effect in Effects[:]:
            effect.update()
            gone = True
            for projectile in effect.particles:
                if projectile[4] > 0:
                    gone = False
                    break
            if gone == True:
                Effects.remove(effect)
        
        #Update orbs.
        for orb in Orbs[:]:
            orb.update()
            if math.hypot(player.x - orb.x, player.y - orb.y) < 15:
                orb.pickUpEffect(player)
                Orbs.remove(orb)
            elif orb.duration <= 0:
                Orbs.remove(orb)
        
        #Update zone area orb.
        for zone in player.areaZones[:]:
            zone.update(enemies)
            if zone.duration <= 0:
                player.areaZones.remove(zone)
        
        #Mekanisme heal orb.
        player.healOrbTimer += 1
        if player.healOrbLevel > 0:
            if player.healOrbTimer >= 1800:
                player.healOrbTimer = 0
                amount = [0, 15, 20, 30][player.healOrbLevel]
                x = player.x + random.randint(-300, 300)
                y = player.y + random.randint(-200, 200)
                Orbs.append(HealOrb(x, y, amount))
                
        #Mekanisme shield orb.
        if player.shieldTimer > 0:
            player.shieldTimer -= 1
        player.shieldOrbTimer += 1
        if player.shieldOrbLevel > 0:
            if player.shieldOrbTimer >= 1800:
                player.shieldOrbTimer = 0
                duration = [0, 3, 8, 15][player.shieldOrbLevel]
                x = player.x + random.randint(-300, 300)
                y = player.y + random.randint(-200, 200)
                Orbs.append(ShieldOrb(x, y, duration))
        
        #Mekanisme area orb.
        player.areaOrbTimer += 1
        if player.areaOrbLevel > 0:
            if player.areaOrbTimer >= 2700:
                player.areaOrbTimer = 0
                x = player.x + random.randint(-300, 300)
                y = player.y + random.randint(-200, 200)
                Orbs.append(AreaOrb(x, y, player.areaOrbLevel))
        
        #Mekanisme freeze orb.
        if player.freezeTimer > 0:
            player.freezeTimer -= 1
        player.freezeOrbTimer += 1
        if player.freezeOrbLevel > 0:
            if player.freezeOrbTimer >= 2700:
                player.freezeOrbTimer = 0
                x = player.x + random.randint(-300, 300)
                y = player.y + random.randint(-200, 200)
                Orbs.append(CryoOrb(x, y, player.freezeOrbLevel))
        
        #Mekanisme overdrive orb.
        if player.overdriveTimer > 0:
            player.overdriveTimer -= 1
        else:
            player.damageMultiplier = 1
        player.overdriveOrbTimer += 1
        if player.overdriveLevel > 0:
            if player.overdriveOrbTimer >= 2700:
                player.overdriveOrbTimer = 0
                x = player.x + random.randint(-300, 300)
                y = player.y + random.randint(-200, 200)
                Orbs.append(OverdriveOrb(x, y, player.overdriveLevel))
        
        #Sistem EXP Gain berdasarkan level player.
        if level < MaxLevel:
            if level <= 20:
                expNeeded = 40 + level * 10
            else:
                expNeeded = 200 + (level - 20) * 35
            if exp >= expNeeded:
                exp = 0
                level += 1
                Buttons.clear()

                #Menggambar interface button.
                y = 60
                for category, upgrades in UpgradeList.items():
                    x = 70
                    for upgrade in upgrades:
                        Buttons.append(Button(x, y, 135, 135, upgrade, category))
                        x += 145
                    y += 195
                state = "levelup"
        
        #Mekanisme Auto-Repair System.
        if player.regen > 0:
            player.hp += player.regen / 120

        #Jika HP player <= 0 -> game over.
        if player.hp <= 0:
            state = "gameover"
        
        #Mencegah terjadi bug HP diatas Max HP.
        if player.hp > player.maxHP:
            player.hp = player.maxHP

        #Visual "Toxic Field" aura.
        if player.toxicLevel > 0:
            pygame.draw.circle(screen, (214, 206, 92), (400, 300), int(player.toxicRadius), 2)
            
        #Menggambar seluruh elemen di screen.
        player.draw(camx, camy)
        if player.shieldTimer > 0:
            pygame.draw.circle(screen, (60, 194, 207), (400, 300), 25, 3)
        if player.overdriveTimer > 0:
            pygame.draw.circle(screen, (245, 166, 230), (400, 300), 20, 3)
        lx, ly = pygame.mouse.get_pos()
        pygame.draw.line(screen, WarnaElemen[player.element], (400, 300), (lx, ly), 3)
        for projectile in Projectiles:
            projectile.draw(camx, camy)
        for enemy in enemies:
            enemy.draw(camx, camy)
        for bubble in Bubbles:
            bubble.draw(camx, camy)
        for effect in Effects:
            effect.draw(camx, camy)
        for text in DamageTexts:
            text.draw(camx, camy)
        for orb in Orbs:
            orb.draw(camx, camy)
        for zone in player.areaZones:
            zone.draw(camx, camy)
        
        #Bar EXP di atas.
        BarWidth = 400
        BarHeight = 18
        x = (800 - BarWidth) // 2
        y = 10
        if level >= MaxLevel:
            expRate = 1
        else:
            if level <= 20:
                expNeeded = 40 + level * 10
            else:
                expNeeded = 200 + (level - 20) * 35
            expRate = exp / expNeeded
        pygame.draw.rect(screen, Gray, (x, y, BarWidth, BarHeight))
        pygame.draw.rect(screen, White, (x, y, BarWidth * expRate, BarHeight))
        if level >= MaxLevel:
            LvText = "MAX"
        else:
            LvText = f"Lv. {level}"
        LevelText = SmallFont.render(LvText, True, (81, 82, 81))
        screen.blit(LevelText, (x + BarWidth//2 - LevelText.get_width()//2, y - 6))

        screen.blit(SmallFont.render(f"HP: {int(player.hp)}/{int(player.maxHP)}", True, White), (10, 5))
        screen.blit(SmallFont.render(f"Score: {score}", True, White), (630, 5))
        screen.blit(SmallFont.render(f"Kills: {kills}", True, White), (10, 25))
        screen.blit(SmallFont.render(f"High Score: {highscore}", True, White), (630, 25))
        
    # ============================================== State: Level Up
    elif state == "levelup":
        cover = pygame.Surface((800, 600)) #Menutup background biar bersih.
        cover.fill(Black)
        screen.blit(cover, (0, 0))
        HoveredCategory = dict()

        #Penulisan text level up vertikal ke bawah.
        LvlText = "LEVEL UP"
        y = 10
        for character in LvlText:
            if character == " ":
                y += 40
                continue
            LvlUpText = LevelFont.render(character, True, White)
            x = (70 - LvlUpText.get_width()) // 2
            screen.blit(LvlUpText, (x, y))
            y += 80

        HoveredData = None
        
        #Menggambar button.
        for button in Buttons:
            if button.draw(PlayerUpgrades) == True:
                HoveredCategory[button.category] = button.data
            
        #Menggambar text kategori.
        yMove = 10
        for category in UpgradeList.keys():
            height = 35
            if category in HoveredCategory:
                text = HoveredCategory[category]["desc"]
                CategoryText = SmallFont.render(text, True, Gray)
            else:
                text = category
                CategoryText = MediumFontSmall.render(text, True, White)
            x = 70 + (720 - CategoryText.get_width()) // 2
            y = yMove + (height - CategoryText.get_height()) // 2
            screen.blit(CategoryText, (x, y))
            yMove += 195
    
        #Menggambar deskripsi saat dihover.
        if HoveredData:
            DescText = MediumFontSmall.render(HoveredData["desc"], True, White)
            x = 70 + (730 - DescText.get_width()) // 2
            screen.blit(DescText, (x, 180))
            
    # ============================================== State: Pause
    elif state == "pause":
        PauseText = BigFont.render("PAUSED", True, White)
        screen.blit(PauseText, ((800 - PauseText.get_width())/2, 250))
        
    # ============================================== State: Game Over
    elif state == "gameover":
        if saved == False:
            if score > highscore:
                highscore = score
                with open("highscore.txt", "w") as f:
                    f.write(str(highscore))
            saved = True
        MainText = BigFont.render("Game Over", True, White)
        RestartText = MediumFontSmall.render("Press R To Restart", True, Gray)
        ScoreText = MediumFontSmall.render(f"Score: {score}", True, White)
        HighscoreText = MediumFontSmall.render(f"High Score: {highscore}", True, White)
        KillsText = MediumFontSmall.render(f"Kills: {kills}", True, White)
        LevelText = MediumFontSmall.render(f"Level Reached: {level}", True, White)
        screen.blit(MainText, ((800 - MainText.get_width())/2, 100))
        screen.blit(RestartText, ((800 - RestartText.get_width())/2, 450))
        screen.blit(ScoreText, ((800 - ScoreText.get_width())/2, 200))
        screen.blit(HighscoreText, ((800 - HighscoreText.get_width())/2, 250))
        screen.blit(KillsText, ((800 - KillsText.get_width())/2, 300))
        screen.blit(LevelText, ((800 - LevelText.get_width())/2, 350))
    
        if pygame.key.get_pressed()[pygame.K_r]:
            player = Player()
            enemies.clear()
            Projectiles.clear()
            Eprojectiles.clear()
            DamageTexts.clear()
            Effects.clear()
            Bubbles.clear()
            PlayerUpgrades.clear()
            Orbs.clear()
            exp, level, score, kills = 0, 1, 0, 0
            saved = False
            state = "menu"
            
    pygame.display.flip()
    clock.tick(60)
