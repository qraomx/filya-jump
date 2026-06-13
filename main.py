import pygame
from time import sleep
from random import randint

# settings of screen
screen_width = 700
screen_height = 750
tile = 50
fps = 60

menu_bg_color = "paleturquoise1"
game_bg_color = "deepskyblue"
heading_color = "cornflowerblue"
button_color1 = "lightskyblue"
button_color2 = "steelblue1"

scroll_thresh = 250
scroll = 0
bg_scroll = 0
max_platforms = 8
gravity = 0.6
score = 0
width_platform = 150
radius = 1
level = "Normal"

show_point = False
go_animation = False
show_score_text = False
filya_show = False
filya_show2 = False
filya_show3 = False
filya_show4 = False
filya_show5 = False
filya_show6 = False
filya_show7 = False
filya_show8 = False

pygame.init()
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("филя")
clock = pygame.time.Clock()

filya5 = pygame.transform.scale(pygame.image.load("Photos\\filya5.png"), (600, 300))
filya_jumper = pygame.image.load("Photos\\filya1.png")
filya_jumper2 = pygame.image.load("Photos\\filya2.png")
filya_jumper3 = pygame.image.load("Photos\\filya3.png")
filya_jumper4 = pygame.image.load("Photos\\filya4.png")
filya_jumper5 = pygame.image.load("Photos\\filya5.png")
filya_jumper6 = pygame.image.load("Photos\\filya6.png")
filya_jumper7 = pygame.image.load("Photos\\filya7.png")
filya_jumper8 = pygame.image.load("Photos\\filya1.png")
filya_platform = pygame.image.load("Photos\\filya1.png")

player_name = filya_jumper


class Player:
    def __init__(self, x, y):
        global player_name, gravity
        self.width = 80
        self.height = 100
        self.img = pygame.transform.scale(player_name, (self.width, self.height))
        self.rect = self.img.get_rect()
        self.rect.center = (x, y)
        self.speed_x = 10
        self.speed_y = -20

    def move(self):
        global score
        scroll = 0
        dx = 0
        dy = 0

        key = pygame.key.get_pressed()

        # Движение влево и вправо
        if key[pygame.K_a] or key[pygame.K_LEFT]:
            dx = -self.speed_x
        elif key[pygame.K_d] or key[pygame.K_RIGHT]:
            dx = self.speed_x

        # Если филя прыгнул за край экрана
        if self.rect.x < -self.width:
            dx += screen_width + self.width

        elif self.rect.x + self.width > screen_height:
            dx -= screen_width + self.width

        # Бесконечный прыжок
        self.speed_y += gravity
        dy += self.speed_y

        # Что делать если филечка попал на платформу
        for platform in platform_group:
            if platform.rect.colliderect(self.rect.x, self.rect.y + dy, self.width, self.height):
                if self.rect.bottom <= platform.rect.centery:
                    if self.speed_y > 0:
                        self.rect.bottom = platform.rect.top
                        dy = 0
                        self.speed_y = -15
                        score += 1

        # Прокрутка
        if self.rect.top <= scroll_thresh:
            if self.speed_y < 0:
                scroll = -dy

        # Оновление переменных
        self.rect.x += dx
        self.rect.y += dy + scroll

        return scroll

    # Отрисововываем это всё
    def draw(self):
        screen.blit(self.img, self.rect)


class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y):
        global width_platform
        pygame.sprite.Sprite.__init__(self)
        self.height = 30
        self.image = pygame.transform.scale(filya_platform, (width_platform, self.height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def update(self, scroll):
        global max_platforms
        self.rect.y += scroll
        if self.rect.top > screen_height:
            self.kill()


# Короче это не нужный код отрисовки заднего фона, но я решил его оставить на всякий случай
def draw_bg(bg_scroll):
    screen.blit(filya5, (0, 0 + bg_scroll))
    screen.blit(filya5, (0, -750 + bg_scroll))


def run_menu():
    from button_and_text import Button, Text
    global score_run, score, radius, go_animation
    menu = True

    heading = Text(bg_pos=(0, 0), text_pos=(180, 0), text="Filya Jump", font="Arial Black", size=60,
                   color_text="navy", bg_color=heading_color, bg_width=screen_width, bg_height=100)

    # Если произошел конец игры и анимация имеет значение True
    if show_score_text:

        start = Button(btn_pos=(100, 300), text_pos=(160, 315),
                       text="Играть заново", btn_width=500, btn_height=120,
                       font="Arial Black", size=45, image="filya4.png",
                       base_color="khaki2", hovering_color=None, action=new_game)

        setting = Button(btn_pos=(100, 450), text_pos=(170, 450),
                         text="Настройки", btn_width=500, btn_height=120,
                         font="Arial Black", size=60, image="filya5.png",
                         base_color="lightpink1", hovering_color=None, action=settings)

        exit = Button(btn_pos=(100, 600), text_pos=(240, 610),
                      text="Выйти", btn_width=500, btn_height=120,
                      font="Arial Black", size=60, image="filya2.png",
                      base_color="steelblue2", hovering_color=None, action=lambda: quit())

    # Начало игры и всё стоит на своих местах, никакох анимаций
    else:

        start = Button(btn_pos=(100, 170), text_pos=(200, 180),
                       text="Начать", btn_width=500, btn_height=150,
                       font="Arial Black", size=70, image="filya4.png",
                       base_color="khaki1", hovering_color=None, action=new_game)

        setting = Button(btn_pos=(100, 350), text_pos=(140, 370),
                         text="Настройки", btn_width=500, btn_height=150,
                         font="Arial Black", size=70, image="filya5.png",
                         base_color="lightpink1", hovering_color=None, action=settings)

        exit = Button(btn_pos=(100, 530), text_pos=(220, 550),
                      text="Выйти", btn_width=500, btn_height=150,
                      font="Arial Black", size=70, image="filya2.png",
                      base_color="steelblue1", hovering_color=None, action=lambda: quit())

    while menu:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()

        # Если анимация в конце игры имеет значение True
        if go_animation:
            if radius < 550:
                radius += 10
                pygame.draw.circle(screen, menu_bg_color, (screen_width // 2, screen_height // 2), radius)

            elif radius == 551:
                screen.fill(menu_bg_color)
                heading.draw()
                start.draw()
                setting.draw()
                exit.draw()

                if show_point:
                    show_points = Text(bg_pos=(50, 150), text_pos=(70, 180),
                                       text=f"Вы проиграли и набрали {score} очков",
                                       font="Arial Black", size=30,
                                       color_text="mediumblue", bg_color=menu_bg_color, bg_width=600, bg_height=100)
                    show_points.draw()

        else:

            screen.fill(menu_bg_color)
            heading.draw()
            start.draw()
            setting.draw()
            exit.draw()

            if show_point:
                show_points = Text(bg_pos=(50, 150), text_pos=(70, 180), text=f"Вы проиграли и набрали {score} очков",
                                   font="Arial Black", size=30,
                                   color_text="navy", bg_color=heading_color, bg_width=600, bg_height=100)
                show_points.draw()

        pygame.display.flip()
        clock.tick(fps)


platform_group = pygame.sprite.Group()

platform = Platform(screen_width // 2 - 75, screen_height - 50)
platform_group.add(platform)


def new_game():
    global platform, score, radius, go_animation, show_score_text
    from button_and_text import Text

    game_over = False
    score = 0

    filya = Player(screen_width // 2, screen_height - 100)

    while True:
        global bg_scroll, show_point

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
        # Если конец игры не произошел
        if not game_over:
            screen.fill(game_bg_color)

            scroll = filya.move()

            if filya.rect.top > screen_height:
                show_score_text = True
                go_animation = True
                game_over = True

            # Отрисовка платформ
            if len(platform_group) < max_platforms:
                x = randint(0, screen_width - 150)
                y = platform.rect.y - randint(100, 150)
                platform = Platform(x, y)
                platform_group.add(platform)

            platform_group.update(scroll)
            platform_group.draw(screen)

            filya.draw()

            score_text = Text(bg_pos=(10, 10), text_pos=(20, 25), text=f"Ваш счёт: {score}", font="Arial Black",
                              size=30,
                              color_text="navy", bg_color="chocolate1", bg_width=250, bg_height=70)
            score_text.draw()

        else:
            show_point = True
            radius = 1

            filya.rect.center = (screen_width // 2, screen_height)

            platform_group.empty()

            platform = Platform(screen_width // 2 - 75, screen_height - 50)
            platform_group.add(platform)

            run_menu()

        clock.tick(fps)
        pygame.display.flip()


def settings():
    from button_and_text import Text, Button

    settings_heading = Text(bg_pos=(0, 0), text_pos=(150, 0), text="Настройки",
                            font="Arial Black", size=65,
                            color_text="navy", bg_color=heading_color, bg_width=screen_width, bg_height=100)

    back = Button(btn_pos=(280, 650), text_pos=(300, 655),
                  text="Назад", btn_width=150, btn_height=60,
                  font="Arial Black", size=30, image="filya4.png",
                  base_color=button_color1, hovering_color=None, action=run_menu)

    skin_selection = Button(btn_pos=(30, 140), text_pos=(50, 170),
                            text="Выбор персонажа", btn_width=300, btn_height=100,
                            font="Arial Black", size=25, image="filya4.png",
                            base_color=button_color2, hovering_color=None, action=selection_skin)

    level = Button(btn_pos=(370, 140), text_pos=(380, 170),
                   text="Уровень сложности", btn_width=300, btn_height=100,
                   font="Arial Black", size=25, image="filya4.png",
                   base_color=button_color2, hovering_color=None, action=selection_level)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()

        screen.fill(menu_bg_color)
        screen.blit(filya5, (50, 300))
        settings_heading.draw()
        skin_selection.draw()
        level.draw()
        back.draw()

        pygame.display.flip()
        clock.tick(fps)


'''Все персонажи'''


def choice_filya():
    global player_name, filya_show, filya_show2, filya_show3, \
        filya_show4, filya_show5, filya_show6, filya_show7, filya_show8

    player_name = filya_jumper

    filya_show = True
    filya_show2 = False
    filya_show3 = False
    filya_show4 = False
    filya_show5 = False
    filya_show6 = False
    filya_show7 = False
    filya_show8 = False


def choice_filya2():
    global player_name, filya_show, filya_show2, filya_show3, \
        filya_show4, filya_show5, filya_show6, filya_show7, filya_show8

    player_name = filya_jumper2

    filya_show = False
    filya_show2 = True
    filya_show3 = False
    filya_show4 = False
    filya_show5 = False
    filya_show6 = False
    filya_show7 = False
    filya_show8 = False


def choice_filya3():
    global player_name, filya_show, filya_show2, filya_show3, \
        filya_show4, filya_show5, filya_show6, filya_show7, filya_show8

    player_name = filya_jumper3

    filya_show = False
    filya_show2 = False
    filya_show3 = True
    filya_show4 = False
    filya_show5 = False
    filya_show6 = False
    filya_show7 = False
    filya_show8 = False


def choice_filya4():
    global player_name, filya_show, filya_show2, filya_show3, \
        filya_show4, filya_show5, filya_show6, filya_show7, filya_show8

    player_name = filya_jumper4

    filya_show = False
    filya_show2 = False
    filya_show3 = False
    filya_show4 = True
    filya_show5 = False
    filya_show6 = False
    filya_show7 = False
    filya_show8 = False


def choice_filya5():
    global player_name, filya_show, filya_show2, filya_show3, \
        filya_show4, filya_show5, filya_show6, filya_show7, filya_show8

    player_name = filya_jumper5

    filya_show = False
    filya_show2 = False
    filya_show3 = False
    filya_show4 = False
    filya_show5 = True
    filya_show6 = False
    filya_show7 = False
    filya_show8 = False


def choice_filya6():
    global player_name, filya_show, filya_show2, filya_show3, \
        filya_show4, filya_show5, filya_show6, filya_show7, filya_show8

    player_name = filya_jumper6

    filya_show = False
    filya_show2 = False
    filya_show3 = False
    filya_show4 = False
    filya_show5 = False
    filya_show6 = True
    filya_show7 = False
    filya_show8 = False


def choice_filya7():
    global player_name, filya_show, filya_show2, filya_show3, \
        filya_show4, filya_show5, filya_show6, filya_show7, filya_show8

    player_name = filya_jumper7

    filya_show = False
    filya_show2 = False
    filya_show3 = False
    filya_show4 = False
    filya_show5 = False
    filya_show6 = False
    filya_show7 = True
    filya_show8 = False


def choice_filya8():
    global player_name, filya_show, filya_show2, filya_show3, \
        filya_show4, filya_show5, filya_show6, filya_show7, filya_show8

    player_name = filya_jumper8

    filya_show = False
    filya_show2 = False
    filya_show3 = False
    filya_show4 = False
    filya_show5 = False
    filya_show6 = False
    filya_show7 = False
    filya_show8 = True


'''Выбор скина'''


def selection_skin():
    from button_and_text import Text, Button
    global vova_show

    skin_selection = Text(bg_pos=(0, 0), text_pos=(10, 5), text="Выбор персонажа",
                          font="Arial Black", size=65,
                          color_text="navy", bg_color=heading_color, bg_width=screen_width, bg_height=100)

    back = Button(btn_pos=(500, 650), text_pos=(520, 655),
                  text="Назад", btn_width=150, btn_height=60,
                  font="Arial Black", size=30, image="filya4.png",
                  base_color="thistle", hovering_color=None, action=settings)

    filya = Button(btn_pos=(50, 120), text_pos=(60, 180),
                   text="Филя", btn_width=120, btn_height=150,
                   font="Arial Black", size=30, image="filya1.png",
                   base_color="khaki", hovering_color=None, action=choice_filya)

    filya2 = Button(btn_pos=(50, 300), text_pos=(55, 350),
                    text="Филя2", btn_width=120, btn_height=150,
                    font="Arial Black", size=30, image="filya2.png",
                    base_color="gold2", hovering_color=None, action=choice_filya2)

    filya3 = Button(btn_pos=(200, 120), text_pos=(220, 180),
                    text="Филя3", btn_width=120, btn_height=150,
                    font="Arial Black", size=30, image="filya3.png",
                    base_color="deepskyblue2", hovering_color=None, action=choice_filya3)

    filya4 = Button(btn_pos=(200, 300), text_pos=(210, 350),
                    text="Филя4", btn_width=120, btn_height=150,
                    font="Arial Black", size=30, image="filya4.png",
                    base_color="chartreuse2", hovering_color=None,
                    action=choice_filya4)

    filya5 = Button(btn_pos=(350, 120), text_pos=(360, 180),
                    text="Филя5", btn_width=120, btn_height=150,
                    font="Arial Black", size=30, image="filya5.png",
                    base_color="sienna2", hovering_color=None,
                    action=choice_filya5)

    filya6 = Button(btn_pos=(350, 300), text_pos=(350, 350),
                    text="Филя6", btn_width=120, btn_height=150,
                    font="Arial Black", size=30, image="filya6.png",
                    base_color="thistle2", hovering_color=None, action=choice_filya6)

    filya7 = Button(btn_pos=(500, 120), text_pos=(520, 180),
                    text="Филя7", btn_width=120, btn_height=150,
                    font="Arial Black", size=30, image="filya7.png",
                    base_color="slateblue1", hovering_color=None, action=choice_filya7)

    filya8 = Button(btn_pos=(500, 300), text_pos=(515, 350),
                    text="Филя8", btn_width=120, btn_height=150,
                    font="Arial Black", size=30, image="filya1.png",
                    base_color="tomato2", hovering_color=None, action=choice_filya8)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()

        screen.fill(menu_bg_color)

        input_level_selection = Text(bg_pos=(0, 500), text_pos=(0, 500), text=f"Вы выбрали:",
                                     font="Arial Black", size=65,
                                     color_text="navy", bg_color=heading_color, bg_width=screen_width - 100,
                                     bg_height=120)

        input_level_selection.draw()
        skin_selection.draw()
        filya.draw()
        filya2.draw()
        filya3.draw()
        filya4.draw()
        filya5.draw()
        filya6.draw()
        filya7.draw()
        filya8.draw()
        back.draw()

        if filya_show:
            screen.blit(pygame.transform.scale(filya_jumper, (80, 100)), (500, 510))
        elif filya_show2:
            screen.blit(pygame.transform.scale(filya_jumper2, (80, 100)), (500, 510))
        elif filya_show3:
            screen.blit(pygame.transform.scale(filya_jumper3, (80, 100)), (500, 510))
        elif filya_show4:
            screen.blit(pygame.transform.scale(filya_jumper4, (80, 100)), (500, 510))
        elif filya_show5:
            screen.blit(pygame.transform.scale(filya_jumper5, (80, 100)), (500, 510))
        elif filya_show6:
            screen.blit(pygame.transform.scale(filya_jumper6, (80, 100)), (500, 510))
        elif filya_show7:
            screen.blit(pygame.transform.scale(filya_jumper7, (80, 100)), (500, 510))
        elif filya_show8:
            screen.blit(pygame.transform.scale(filya_jumper8, (80, 100)), (500, 510))

        pygame.display.flip()
        clock.tick(fps)


'''Уровни'''


def easy_level():
    global level, width_platform, gravity
    level = "Easy"
    width_platform = 150
    gravity = 0.4


def normal_level():
    global level, width_platform, gravity
    level = "Normal"
    width_platform = 100
    gravity = 0.45


def hard_level():
    global level, width_platform, gravity
    level = "Hard"
    width_platform = 60
    gravity = 0.5


def ultrahard_level():
    global level, width_platform, gravity
    level = "Ultrahard"
    width_platform = 40
    gravity = 0.6


'''Выбор уровня'''


def selection_level():
    global level
    from button_and_text import Text, Button

    heading_level = Text(bg_pos=(0, 0), text_pos=(70, 5), text="Уровень сложности",
                         font="Arial Black", size=50,
                         color_text="navy", bg_color=heading_color, bg_width=screen_width, bg_height=100)

    back = Button(btn_pos=(500, 650), text_pos=(520, 655),
                  text="Назад", btn_width=150, btn_height=60,
                  font="Arial Black", size=30, image="filya1.png",
                  base_color="thistle", hovering_color=None, action=settings)

    level1 = Button(btn_pos=(100, 150), text_pos=(150, 150),
                    text="Easy", btn_width=300, btn_height=70,
                    font="Arial Black", size=40, image="filya2.png",
                    base_color="deepskyblue2", hovering_color=None,
                    action=easy_level)

    level2 = Button(btn_pos=(100, 250), text_pos=(150, 250),
                    text="Normal", btn_width=300, btn_height=70,
                    font="Arial Black", size=40, image="filya3.png",
                    base_color="lawngreen", hovering_color=None, action=normal_level)

    level3 = Button(btn_pos=(100, 350), text_pos=(150, 350),
                    text="Hard", btn_width=300, btn_height=70,
                    font="Arial Black", size=40, image="filya4.png",
                    base_color="yellow", hovering_color=None, action=hard_level)

    level4 = Button(btn_pos=(100, 450), text_pos=(150, 450),
                    text="Ultrahard", btn_width=300, btn_height=70,
                    font="Arial Black", size=40, image="filya5.png",
                    base_color="red2", hovering_color=None, action=ultrahard_level)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                quit()

        screen.fill(menu_bg_color)

        heading_level.draw()
        level1.draw()
        level2.draw()
        level3.draw()
        level4.draw()
        input_level_selection = Text(bg_pos=(0, 550), text_pos=(10, 560), text=f"Текущий уровень сложности: {level}",
                                     font="Arial Black", size=28,
                                     color_text="navy", bg_color=heading_color, bg_width=screen_width - 50,
                                     bg_height=70)
        input_level_selection.draw()
        back.draw()

        pygame.display.flip()
        clock.tick(fps)


'''Ура победа ты прочитал код до конца:)'''
run_menu()
#test
print(1)