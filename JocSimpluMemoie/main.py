import pygame
from memory_game_classes import MemoryGame

# Inițializăm pygame
pygame.init()

# Setăm dimensiunile ecranului
screen_width = 840
screen_height = 640
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Jocul de Memorie cu Pisici")


# Funcția principală a jocului
def main():
    # Inițializăm jocul
    game = MemoryGame(rows=4, columns=4, sound_enabled=True, music_enabled=True)

    # Pre-fetching imagini de la API (cu ecran de loading)
    game.fetch_images(8, screen)

    # Loop-ul principal al jocului
    running = True
    while running:
        screen.fill((0, 0, 0))  # Setează fundalul la negru

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                game.handle_click(event.pos)

        # Verificăm pentru potriviri
        game.check_for_match()

        # Verificăm dacă s-a câștigat jocul
        if game.check_win():
            game.calculate_final_score()
            print(f"Felicitări! Ai câștigat cu {game.score} puncte!")
            running = False

        # Afișăm imaginile pe ecran
        for image in game.memory_images:
            image.display(screen)

        pygame.display.update()

    pygame.quit()


# Pornim jocul
if __name__ == "__main__":
    main()
