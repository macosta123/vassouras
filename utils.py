# Funções utilitárias para o jogo Univassouras
import pygame

def desenhar_texto_input(surface, texto, rect, fonte_usada, cor_borda, cor_texto):
    shadow_rect = rect.move(2, 2)
    pygame.draw.rect(surface, (180, 180, 220), shadow_rect, border_radius=10)
    pygame.draw.rect(surface, (230, 230, 255), rect, border_radius=10)
    pygame.draw.rect(surface, cor_borda, rect, 2, border_radius=10)
    texto_surface = fonte_usada.render(texto, True, cor_texto)
    surface.blit(texto_surface, (rect.x + 8, rect.y + (rect.height - texto_surface.get_height()) // 2))

def desenhar_dropdown(surface, cursos, index, rect, fonte, cor_fundo, cor_borda, cor_texto):
    pygame.draw.rect(surface, cor_fundo, rect, border_radius=5)
    pygame.draw.rect(surface, cor_borda, rect, 2, border_radius=5)
    texto = fonte.render(cursos[index], True, cor_texto)
    surface.blit(texto, (rect.x + 10, rect.y + (rect.height - texto.get_height()) // 2))
