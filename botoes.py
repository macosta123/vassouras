import pygame

# Cores padrão para botões (pode ser sobrescrito pelo main)
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)

class Button:
    def __init__(self, rect, color, text, font, text_color=BRANCO, border_radius=12, shadow=True):
        self.rect = pygame.Rect(rect)
        self.color = color
        self.text = text
        self.font = font
        self.text_color = text_color
        self.hovered = False
        self.border_radius = border_radius
        self.shadow = shadow

    def draw(self, surface):
        # Sombra
        if self.shadow:
            shadow_rect = self.rect.move(3, 3)
            pygame.draw.rect(surface, (50, 50, 50), shadow_rect, border_radius=self.border_radius)
        # Gradiente simples
        cor_base = tuple(min(255, c + 30) if self.hovered else c for c in self.color)
        cor_top = tuple(min(255, c + 60) if self.hovered else min(255, c + 30) for c in self.color)
        grad_surf = pygame.Surface(self.rect.size, pygame.SRCALPHA)
        for y in range(self.rect.height):
            ratio = y / self.rect.height
            cor = tuple(int(cor_top[i] * (1 - ratio) + cor_base[i] * ratio) for i in range(3))
            pygame.draw.line(grad_surf, cor, (0, y), (self.rect.width, y))
        surface.blit(grad_surf, self.rect.topleft)
        # Borda
        pygame.draw.rect(surface, PRETO, self.rect, 2, border_radius=self.border_radius)
        # Texto centralizado e organizado
        lines = self.text.split('\n')
        total_height = sum([self.font.size(line)[1] for line in lines])
        y_offset = self.rect.y + (self.rect.height - total_height) // 2
        for line in lines:
            text_surf = self.font.render(line, True, self.text_color)
            text_rect = text_surf.get_rect(centerx=self.rect.centerx, y=y_offset)
            surface.blit(text_surf, text_rect)
            y_offset += text_surf.get_height() + 2

    def update_hover(self, mouse_pos):
        self.hovered = self.rect.collidepoint(mouse_pos)

    def is_clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos)
