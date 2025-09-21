import pygame

pygame.init()
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("Triqui")

fondo = pygame.image.load('static/tictactoe_background.png')
fondo = pygame.transform.scale(fondo, (500, 500))

circulo_img = pygame.image.load('static/circule.png')
circulo_img = pygame.transform.scale(circulo_img, (125, 125))

equis_img = pygame.image.load('static/x.png')
equis_img = pygame.transform.scale(equis_img, (125, 125))

# Tablero lógico del juego
tablero = [['', '', ''], ['', '', ''], ['', '', '']]

# Turno inicial: 'x' empieza
turno = 'x'
game_over = False
empate = False
mensaje = ''

# Configurar fuente
font = pygame.font.Font(None, 36)

def verificar_victoria(tablero):
    # Filas
    for fila in tablero:
        if fila[0] == fila[1] == fila[2] != '':
            return True
    # Columnas
    for col in range(3):
        if tablero[0][col] == tablero[1][col] == tablero[2][col] != '':
            return True
    # Diagonales
    if tablero[0][0] == tablero[1][1] == tablero[2][2] != '':
        return True
    if tablero[0][2] == tablero[1][1] == tablero[2][0] != '':
        return True
    return False

def hay_empate(tablero):
    for fila in tablero:
        for celda in fila:
            if celda == '':
                return False
    return True

while not game_over:
    clock = pygame.time.Clock()
    clock.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        elif event.type == pygame.MOUSEBUTTONDOWN and not empate and not game_over:
            mouse_pos = pygame.mouse.get_pos()
            fila = mouse_pos[1] // 150  # 450 entre 3 casillas
            columna = mouse_pos[0] // 150
            if 0 <= fila < 3 and 0 <= columna < 3 and tablero[fila][columna] == '':
                tablero[fila][columna] = turno
                if verificar_victoria(tablero):
                    empate = True
                    # Dos líneas de mensaje, color blanco
                    linea1 = "¡FELICITACIONES, GANO!"
                    linea2 = "JUGADOR 1 (o)" if turno == 'o' else "JUGADOR 2 (x)"
                elif hay_empate(tablero):
                    empate = True
                    linea1 = "¡EMPATE!"
                    linea2 = ""
                else:
                    turno = 'o' if turno == 'x' else 'x'

    # Dibujar fondo y piezas
    screen.blit(fondo, (0, 0))
    for fila in range(3):
        for columna in range(3):
            x_pos = columna * 150 + 40
            y_pos = fila * 150 + 50
            if tablero[fila][columna] == 'o':
                screen.blit(circulo_img, (x_pos, y_pos))
            elif tablero[fila][columna] == 'x':
                screen.blit(equis_img, (x_pos, y_pos))

    # Mostrar mensaje de victoria o empate (blanco, dos líneas)
    if empate or game_over:
        texto1 = font.render("¡FELICITACIONES, GANO!", True, (255, 255, 255))  # Blanco
        if not linea2:  # Si es empate, solo una línea
            text1_rect = texto1.get_rect(center=(screen.get_width()//2, screen.get_height()//2))
            screen.blit(texto1, text1_rect)
        else:  # Si hay ganador, dos líneas centradas
            texto2 = font.render(linea2, True, (255, 255, 255))
            text1_rect = texto1.get_rect(center=(screen.get_width()//2, screen.get_height()//2 - 20))
            text2_rect = texto2.get_rect(center=(screen.get_width()//2, screen.get_height()//2 + 20))
            screen.blit(texto1, text1_rect)
            screen.blit(texto2, text2_rect)

    pygame.display.update()

pygame.quit()
