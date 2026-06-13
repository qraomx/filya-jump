import pygame


class Button():
    def __init__(self, btn_pos, text_pos, text, size, image, btn_width, btn_height,
                 font, base_color, hovering_color, action):
        self.btn_width, self.btn_height = btn_width, btn_height
        self.pos_x = btn_pos[0]
        self.pos_y = btn_pos[1]
        self.text_x = text_pos[0]
        self.text_y = text_pos[1]
        self.text = text
        self.font = font
        self.size = size
        self.image = pygame.transform.scale(pygame.image.load("Photos\\" + image), (self.btn_width, self.btn_height))
        self.rect = self.image.get_rect()
        self.rect.topleft = (self.pos_x, self.pos_y)
        self.base_color, self.hovering_color = base_color, hovering_color
        self.action = action

    def draw(self):
        from main import screen
        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()

        if self.rect.collidepoint(mouse_pos):
            if self.image is None:
                pygame.draw.rect(screen, self.hovering_color, (self.pos_x, self.pos_y, self.btn_width, self.btn_height))
            else:
                screen.blit(self.image, (self.pos_x,self.pos_y))

            if mouse_pressed[0] == 1 and self.action is not None:
                self.action()

        else:
            pygame.draw.rect(screen, self.base_color, (self.pos_x, self.pos_y, self.btn_width, self.btn_height))

        font = pygame.font.SysFont(self.font, self.size)
        text = font.render(self.text, True, "black")
        screen.blit(text, (self.text_x, self.text_y))


class Text:
    def __init__(self, bg_pos, text_pos, text, font, size, color_text, bg_color, bg_width, bg_height):
        self.text_x = text_pos[0]
        self.text_y = text_pos[1]
        self.bg_x = bg_pos[0]
        self.bg_y = bg_pos[1]
        self.text = text
        self.font = font
        self.size = size
        self.color_text = color_text
        self.bg_color = bg_color
        self.bg_width = bg_width
        self.bg_height = bg_height

    def draw(self):
        from main import screen
        pygame.draw.rect(screen, self.bg_color, (self.bg_x, self.bg_y, self.bg_width, self.bg_height))

        font = pygame.font.SysFont(self.font, self.size)
        text = font.render(self.text, True, self.color_text)
        screen.blit(text, (self.text_x, self.text_y))
