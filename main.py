import pygame
import sys
from game_logic import *
from ai_logic import minimax

pygame.init()

SQUARESIZE = 100
WIDTH = COLUMN_COUNT * SQUARESIZE
HEIGHT = ROW_COUNT * SQUARESIZE

BLUE = (0, 0, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Connect 4 AI")

board = create_board()
game_over = False
turn = 0  # 0 = Player, 1 = AI


def draw_board(board):
    for c in range(COLUMN_COUNT):
        for r in range(ROW_COUNT):
            pygame.draw.rect(screen, BLUE,
                             (c * SQUARESIZE, r * SQUARESIZE,
                              SQUARESIZE, SQUARESIZE))

            piece = board[r][c]
            color = BLACK
            if piece == PLAYER:
                color = RED
            elif piece == AI:
                color = YELLOW

            pygame.draw.circle(screen, color,
                               (int(c * SQUARESIZE + SQUARESIZE / 2),
                                int(r * SQUARESIZE + SQUARESIZE / 2)),
                               40)

    pygame.display.update()


draw_board(board)

while not game_over:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Player move
        if event.type == pygame.MOUSEBUTTONDOWN and turn == 0:
            posx = event.pos[0]
            col = posx // SQUARESIZE

            if is_valid_location(board, col):
                row = get_next_open_row(board, col)
                drop_piece(board, row, col, PLAYER)

                if winning_move(board, PLAYER):
                    print("You win!")
                    game_over = True

                turn = 1
                draw_board(board)

    # AI Move
    if turn == 1 and not game_over:
        col, _ = minimax(board, 4, -float("inf"), float("inf"), True)

        if is_valid_location(board, col):
            row = get_next_open_row(board, col)
            drop_piece(board, row, col, AI)

            if winning_move(board, AI):
                print("AI wins!")
                game_over = True

            turn = 0
            draw_board(board)
