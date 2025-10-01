# ============================================
# Sierpinski animado paso a paso (turtle)
# Autor: Mario Gabriel Martinez Garduño (adaptado)
# ============================================

import turtle as tt
from math import sqrt
from time import sleep

# -------- Parámetros de animación / figura --------
PROFUNDIDAD     = 4     # 5-7 va bien
LADO            = 600    # tamaño del triángulo inicial
COLOR_FONDO     = "#f3f7f3"
COLOR_BORDE     = "#1f177a"
PALETA          = ["#a11cdf", "#3690CC", "#eb4a15", "#9b5e64", "#6de1c1", "#28e231", "#c58cff"]

# Animación
DELAY           = 0.002  # pausa entre microtrazos (más alto = más lento)
PASOS_LINEA     = 25     # cuántos segmentos se usa para “dibujar” cada lado

# --------- Utilidades geométricas ---------
def triangulo_equilatero(cx, cy, lado):
    h = (sqrt(3)/2) * lado
    A = (cx - lado/2, cy - h/3)
    B = (cx + lado/2, cy - h/3)
    C = (cx,         cy + 2*h/3)
    return A, B, C

def punto_medio(p, q):
    return ((p[0]+q[0])/2, (p[1]+q[1])/2)

# --------- Setup turtle ---------
scr = tt.Screen()
scr.title("Sierpinski animado -- turtle")
scr.bgcolor(COLOR_FONDO)

pen = tt.Turtle(visible=False)
pen.speed(1)
pen.pensize(1.6)
pen.pencolor(COLOR_BORDE)

# Usamos control manual del refresco
scr.tracer(0, 0)

def mover_animado(desde, hasta):
    """Dibuja la línea desde->hasta en varios segmentos para ver el trazo."""
    x0, y0 = desde
    x1, y1 = hasta
    pen.up(); pen.goto(x0, y0); pen.down()
    for s in range(1, PASOS_LINEA + 1):
        t = s / PASOS_LINEA
        x = x0 + (x1 - x0) * t
        y = y0 + (y1 - y0) * t
        pen.goto(x, y)
        scr.update()
        sleep(DELAY)

def triangulo_relleno_animado(verts, nivel):
    """Dibuja contorno animado y luego rellena suavemente el triángulo base."""
    A, B, C = verts
    # contorno
    mover_animado(A, B)
    mover_animado(B, C)
    mover_animado(C, A)
    
      # relleno (rápido para no alargar demasiado)
    pen.fillcolor(PALETA[nivel % len(PALETA)])
    pen.pencolor(PALETA[nivel % len(PALETA)])
    pen.up(); pen.goto(A); pen.down()
    pen.begin_fill()
    pen.goto(B); pen.goto(C); pen.goto(A)
    pen.end_fill()
    # regresa el color del borde
    pen.pencolor(COLOR_BORDE)

def sierpinski(vertice, nivel):
    """Versión recursiva que anima el dibujo poco a poco."""
    if nivel == 0:
        triangulo_relleno_animado(vertice, nivel=0)
        return

    # Dibuja un contorno suave del triángulo actual (opcional, decorativo)
    A, B, C = vertice
    mover_animado(A, B)
    mover_animado(B, C)
    mover_animado(C, A)

    # Subdivisión
    AB = punto_medio(A, B)
    BC = punto_medio(B, C)
    CA = punto_medio(C, A)

    # Recurre SOLO en los 3 triángulos exteriores (el central se omite)
    sierpinski((A, AB, CA), nivel - 1)
    sierpinski((AB, B, BC), nivel - 1)
    sierpinski((CA, BC, C), nivel - 1)

def main():
    # Triángulo inicial, un poco abajo para centrado visual
    verts = triangulo_equilatero(0, -40, LADO)
    sierpinski(verts, PROFUNDIDAD)
    scr.update()
    scr.exitonclick()

if __name__ == "__main__":
    main()