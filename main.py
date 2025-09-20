import pygame
import sys
import math

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 600
LINE_WIDTH = 15
BOARD_ROWS = 3
BOARD_COLS = 3
SQUARE_SIZE = WIDTH // BOARD_COLS
CIRCLE_RADIUS = SQUARE_SIZE // 3
CIRCLE_WIDTH = 15
CROSS_WIDTH = 25
SPACE = SQUARE_SIZE // 4

# Colors
BG_COLOR = (28, 170, 156)
LINE_COLOR = (23, 145, 135)
CIRCLE_COLOR = (239, 231, 200)
CROSS_COLOR = (66, 66, 66)
TEXT_COLOR = (255, 255, 255)

# Setup display
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")
screen.fill(BG_COLOR)

# Board
board = [[None for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]

# Players
PLAYER_X = "X"
PLAYER_O = "O"
current_player = PLAYER_X
game_over = False
human_vs_ai = False  # Default mode

# Fonts
font = pygame.font.Font(None, 60)
menu_font = pygame.font.Font(None, 80)


def draw_lines():
    # Horizontal
    for row in range(1, BOARD_ROWS):
        pygame.draw.line(screen, LINE_COLOR, (0, row * SQUARE_SIZE), (WIDTH, row * SQUARE_SIZE), LINE_WIDTH)
    # Vertical
    for col in range(1, BOARD_COLS):
        pygame.draw.line(screen, LINE_COLOR, (col * SQUARE_SIZE, 0), (col * SQUARE_SIZE, HEIGHT), LINE_WIDTH)


def draw_figures():
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == PLAYER_O:
                pygame.draw.circle(screen, CIRCLE_COLOR,
                                   (int(col * SQUARE_SIZE + SQUARE_SIZE // 2),
                                    int(row * SQUARE_SIZE + SQUARE_SIZE // 2)),
                                   CIRCLE_RADIUS, CIRCLE_WIDTH)
            elif board[row][col] == PLAYER_X:
                pygame.draw.line(screen, CROSS_COLOR,
                                 (col * SQUARE_SIZE + SPACE, row * SQUARE_SIZE + SQUARE_SIZE - SPACE),
                                 (col * SQUARE_SIZE + SQUARE_SIZE - SPACE, row * SQUARE_SIZE + SPACE), CROSS_WIDTH)
                pygame.draw.line(screen, CROSS_COLOR,
                                 (col * SQUARE_SIZE + SPACE, row * SQUARE_SIZE + SPACE),
                                 (col * SQUARE_SIZE + SQUARE_SIZE - SPACE, row * SQUARE_SIZE + SQUARE_SIZE - SPACE),
                                 CROSS_WIDTH)


def mark_square(row, col, player):
    board[row][col] = player


def available_square(row, col):
    return board[row][col] is None


def is_board_full():
    return all(all(cell is not None for cell in row) for row in board)


def check_win(player):
    # Vertical
    for col in range(BOARD_COLS):
        if all(board[row][col] == player for row in range(BOARD_ROWS)):
            return True

    # Horizontal
    for row in range(BOARD_ROWS):
        if all(board[row][col] == player for col in range(BOARD_COLS)):
            return True

    # Diagonal
    if all(board[i][i] == player for i in range(BOARD_ROWS)) or all(board[i][BOARD_ROWS - i - 1] == player for i in range(BOARD_ROWS)):
        return True

    return False


def restart():
    global board, current_player, game_over
    board = [[None for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]
    screen.fill(BG_COLOR)
    draw_lines()
    current_player = PLAYER_X
    game_over = False


# Minimax AI
def minimax(temp_board, depth, is_maximizing):
    if check_win(PLAYER_O):
        return 1
    if check_win(PLAYER_X):
        return -1
    if is_board_full():
        return 0

    if is_maximizing:
        best_score = -math.inf
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if temp_board[row][col] is None:
                    temp_board[row][col] = PLAYER_O
                    score = minimax(temp_board, depth + 1, False)
                    temp_board[row][col] = None
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLS):
                if temp_board[row][col] is None:
                    temp_board[row][col] = PLAYER_X
                    score = minimax(temp_board, depth + 1, True)
                    temp_board[row][col] = None
                    best_score = min(score, best_score)
        return best_score


def ai_move():
    best_score = -math.inf
    move = None
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] is None:
                board[row][col] = PLAYER_O
                score = minimax(board, 0, False)
                board[row][col] = None
                if score > best_score:
                    best_score = score
                    move = (row, col)
    if move:
        mark_square(move[0], move[1], PLAYER_O)


def menu_screen():
    screen.fill(BG_COLOR)
    title = menu_font.render("TIC TAC TOE", True, TEXT_COLOR)
    human_text = font.render("1. Human vs Human", True, TEXT_COLOR)
    ai_text = font.render("2. Human vs Computer", True, TEXT_COLOR)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 100))
    screen.blit(human_text, (WIDTH // 2 - human_text.get_width() // 2, 250))
    screen.blit(ai_text, (WIDTH // 2 - ai_text.get_width() // 2, 350))
    pygame.display.update()


# Game states
MENU = "menu"
GAME = "game"
state = MENU

# Main loop
running = True
draw_lines()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            sys.exit()

        if state == MENU:
            menu_screen()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:  # Human vs Human
                    human_vs_ai = False
                    state = GAME
                    restart()
                elif event.key == pygame.K_2:  # Human vs Computer
                    human_vs_ai = True
                    state = GAME
                    restart()

        elif state == GAME:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:  # Restart game
                    restart()
                if event.key == pygame.K_m:  # Back to Menu
                    state = MENU

            if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                mouseX = event.pos[0] // SQUARE_SIZE
                mouseY = event.pos[1] // SQUARE_SIZE

                if available_square(mouseY, mouseX):
                    mark_square(mouseY, mouseX, current_player)
                    if check_win(current_player):
                        game_over = True
                    current_player = PLAYER_O if current_player == PLAYER_X else PLAYER_X

            # AI move
            if human_vs_ai and current_player == PLAYER_O and not game_over:
                ai_move()
                if check_win(PLAYER_O):
                    game_over = True
                current_player = PLAYER_X

            draw_figures()
            if game_over or is_board_full():
                text = font.render("Game Over! Press R to Restart / M for Menu", True, (255, 255, 255))
                screen.blit(text, (30, HEIGHT // 2 - 30))

    pygame.display.update()
