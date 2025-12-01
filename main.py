import numpy as np
import matplotlib.pyplot as plt

# Настройка для имитации рисунка от руки
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 11

# Создаем фигуру
fig, ax = plt.subplots(1, 1, figsize=(14, 10))

# Определяем ОДУ
def f(x, y):
    return 0.4 * y - 0.15 * x

# Точное решение (с мелким шагом для гладкой кривой)
def exact_solution(x0, y0, x_end, steps=5000):
    h = (x_end - x0) / steps
    x_vals = [x0]
    y_vals = [y0]
    x, y = x0, y0
    for _ in range(steps):
        k1 = f(x, y)
        k2 = f(x + h, y + h * k1)
        y = y + h * (k1 + k2) / 2
        x = x + h
        x_vals.append(x)
        y_vals.append(y)
    return np.array(x_vals), np.array(y_vals)

# ============ ПАРАМЕТРЫ ============
x0, y0 = 1.0, 1.5
h = 1.5

# ============ НАСТРОЙКА ОСЕЙ ============
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['right'].set_color('none')
ax.spines['top'].set_color('none')
ax.xaxis.set_ticks_position('bottom')
ax.yaxis.set_ticks_position('left')

# Стрелки на осях
ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False, markersize=8)
ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False, markersize=8)

# Подписи осей
ax.text(3.8, -0.15, 'x', fontsize=14, fontweight='bold')
ax.text(-0.15, 4.0, 'y', fontsize=14, fontweight='bold')

# ============ ТОЧНОЕ РЕШЕНИЕ ============
x_exact, y_exact = exact_solution(x0-0.3, y0-0.3, x0 + h + 0.3, 3000)
ax.plot(x_exact, y_exact, 'g-', linewidth=2.5, alpha=0.7, label='y(x)')

# ============ НАЧАЛЬНАЯ ТОЧКА ============
ax.plot(x0, y0, 'ko', markersize=10, zorder=10)
ax.text(x0 - 0.25, y0 - 0.2, r'$(x_n, y_n)$', fontsize=13, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8))

# Вертикальная и горизонтальная пунктирные линии
ax.plot([x0, x0], [0, y0], 'k--', linewidth=0.8, alpha=0.5)
ax.text(x0, -0.15, r'$x_n$', fontsize=12, ha='center', fontweight='bold')
ax.plot([0, x0], [y0, y0], 'k--', linewidth=0.8, alpha=0.5)
ax.text(-0.2, y0, r'$y_n$', fontsize=12, ha='right', va='center', fontweight='bold')

# ============ ШАГ 1: k₁ = f(xₙ, yₙ) ============
k1 = f(x0, y0)

# Касательная в точке (xₙ, yₙ) с наклоном k₁
tangent_len = 0.6
ax.arrow(x0, y0, tangent_len, k1 * tangent_len,
         head_width=0.1, head_length=0.1,
         fc='blue', ec='blue', linewidth=2, alpha=0.8, zorder=8)

ax.text(x0 + tangent_len * 0.5, y0 + k1 * tangent_len * 0.5 + 0.25,
        r'$k_1$', fontsize=13, color='blue', fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='lightblue', alpha=0.8))

# ============ ПРОМЕЖУТОЧНАЯ ТОЧКА (полный шаг h) ============
x_mid = x0 + h  # ПОЛНЫЙ шаг h
y_mid = y0 + h * k1  # ПОЛНЫЙ шаг h

ax.plot(x_mid, y_mid, 'ks', markersize=11, zorder=10)
ax.plot([x0, x_mid], [y0, y_mid], 'b--', linewidth=1.5, alpha=0.6)

ax.text(x_mid + 0.15, y_mid + 0.25,
        r'$(x_n + h_n, y_n + h_n \cdot k_1)$',
        fontsize=11, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8))

ax.plot([x_mid, x_mid], [0, y_mid], 'k--', linewidth=0.8, alpha=0.5)
ax.text(x_mid, -0.15, r'$x_n + h_n$', fontsize=11, ha='center', fontweight='bold')

# ============ ШАГ 2: k₂ = f(xₙ + hₙ, yₙ + hₙ·k₁) ============
k2 = f(x_mid, y_mid)

# Касательная в промежуточной точке с наклоном k₂
ax.arrow(x_mid, y_mid, tangent_len * 0.8, k2 * tangent_len * 0.8,
         head_width=0.1, head_length=0.1,
         fc='red', ec='red', linewidth=2, alpha=0.8, zorder=8)

ax.text(x_mid + tangent_len * 0.5, y_mid + k2 * tangent_len * 0.5 - 0.3,
        r'$k_2$', fontsize=13, color='red', fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='lightcoral', alpha=0.8))

# ============ КОНЕЧНАЯ ТОЧКА (усреднение наклонов) ============
x1 = x0 + h
y1 = y0 + h * (k1 + k2) / 2  # УСРЕДНЕНИЕ наклонов

ax.plot(x1, y1, 'r^', markersize=12, zorder=10)
ax.plot([x0, x1], [y0, y1], 'r-', linewidth=2, alpha=0.7)

# Пунктирная линия от промежуточной точки к конечной для визуализации
ax.plot([x_mid, x1], [y_mid, y1], 'r--', linewidth=1, alpha=0.5)

ax.text(x1 + 0.15, y1 + 0.15,
        r'$(x_{n+1}, y_{n+1})$', fontsize=13, color='red', fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.2', facecolor='white', alpha=0.8))

ax.plot([x1, x1], [0, y1], 'k--', linewidth=0.8, alpha=0.5)
ax.text(x1, -0.15, r'$x_n + h_n$', fontsize=11, ha='center', fontweight='bold')
ax.plot([0, x1], [y1, y1], 'k--', linewidth=0.8, alpha=0.5)
ax.text(-0.2, y1, r'$y_{n+1}$', fontsize=11, ha='right', va='center', fontweight='bold')

# ============ ОБОЗНАЧЕНИЕ ШАГА hₙ ============
y_arrow = y0 - 0.7
ax.annotate('', xy=(x1, y_arrow), xytext=(x0, y_arrow),
            arrowprops=dict(arrowstyle='<->', color='black', lw=2))
ax.text((x0 + x1) / 2, y_arrow - 0.2, r'$h_n$',
        fontsize=13, ha='center', fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7))

# ============ УГЛЫ α И β ============
angle_radius = 0.3
angle_alpha = np.linspace(0, np.arctan(k1), 30)
ax.plot(x0 + angle_radius * np.cos(angle_alpha),
        y0 + angle_radius * np.sin(angle_alpha),
        'b-', linewidth=1.5)
ax.text(x0 + 0.45, y0 + 0.15, r'$\alpha$', fontsize=11, color='blue', fontweight='bold')

angle_beta = np.linspace(0, np.arctan(k2), 30)
ax.plot(x_mid + angle_radius * np.cos(angle_beta),
        y_mid + angle_radius * np.sin(angle_beta),
        'r-', linewidth=1.5)
ax.text(x_mid + 0.45, y_mid + 0.1, r'$\beta$', fontsize=11, color='red', fontweight='bold')

# ============ ФОРМУЛЫ И ПОЯСНЕНИЯ ============
formulas = r"""$\mathbf{Модифицированный\;метод\;Эйлера\;(РК2):}$

$k_1 = f(x_n, y_n)$

$k_2 = f(x_n + h_n, y_n + h_n \cdot k_1)$

$y_{n+1} = y_n + \frac{h_n}{2} \cdot [k_1 + k_2]$

$x_{n+1} = x_n + h_n$
"""

props = dict(boxstyle='round,pad=0.8', facecolor='lightyellow',
             alpha=0.95, edgecolor='orange', linewidth=2)
ax.text(0.02, 0.98, formulas, transform=ax.transAxes,
        fontsize=11, verticalalignment='top',
        bbox=props, family='serif')

explanation = r"""$\blacksquare$ - промежуточная точка, полученная
методом Эйлера из $(x_n, y_n)$ с шагом $h_n$

$\blacktriangle$ - конечная точка, полученная методом
Рунге-Кутты 2-го порядка (усреднение наклонов)

$tg\,\alpha = k_1$
$tg\,\beta = k_2$

Метод РК2 использует при построении промежуточную
точку, полученную методом Эйлера из $(x_n, y_n)$
с шагом $h_n$ ($k_1 = f(x_n, y_n)$), в которой
вычисляется касательная с наклоном
$k_2 = f(x_n + h_n, y_n + h_n \cdot k_1)$.
Дальше, усредняя коэффициенты наклона $k_1$ и $k_2$
($\frac{k_1 + k_2}{2}$), получаем точку
$(x_{n+1}, y_{n+1})$ с шагом $h_n$.
"""

props2 = dict(boxstyle='round,pad=0.6', facecolor='white',
              alpha=0.95, edgecolor='black', linewidth=1.5)
ax.text(0.98, 0.55, explanation, transform=ax.transAxes,
        fontsize=9.5, verticalalignment='top', horizontalalignment='right',
        bbox=props2, family='serif')

# ============ НАСТРОЙКА ГРАФИКА ============
ax.set_xlim(-0.5, 4)
ax.set_ylim(-1.5, 4)
ax.set_aspect('equal')
ax.grid(True, alpha=0.2, linestyle='--', linewidth=0.5)

plt.tight_layout()
plt.show()

# ============ ЧИСЛЕННЫЕ ЗНАЧЕНИЯ ============
print("=" * 80)
print(" " * 25 + "ЧИСЛЕННЫЕ РАСЧЁТЫ")
print("=" * 80)
print(f"\nИсходные данные:")
print(f"  Начальная точка: (x_n, y_n) = ({x0}, {y0})")
print(f"  Шаг: h_n = {h}")
print(f"  Функция: f(x, y) = 0.4y - 0.15x")
print(f"\nШаг 1:")
print(f"  k₁ = f({x0}, {y0}) = {k1:.6f}")
print(f"  tg(α) = k₁ = {k1:.6f}")
print(f"\nПромежуточная точка (■):")
print(f"  x_промежуточная = x_n + h_n = {x0} + {h} = {x_mid:.6f}")
print(f"  y_промежуточная = y_n + h_n·k₁ = {y0} + {h}·{k1:.6f} = {y_mid:.6f}")
print(f"\nШаг 2:")
print(f"  k₂ = f({x_mid:.6f}, {y_mid:.6f}) = {k2:.6f}")
print(f"  tg(β) = k₂ = {k2:.6f}")
print(f"\nКонечная точка (▲):")
print(f"  x_{{n+1}} = x_n + h_n = {x0} + {h} = {x1:.6f}")
print(f"  y_{{n+1}} = y_n + (h_n/2)·(k₁ + k₂) = {y0} + ({h}/2)·({k1:.6f} + {k2:.6f}) = {y1:.6f}")
print("=" * 80)