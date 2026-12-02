import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# УПРАЖНЕНИЕ №2: График квадратичной функции
# ==========================================
def exercise_2():
    x = np.arange(-5, 5, 0.01)
    y = x**2 - x - 6
    
    plt.figure(figsize=(8, 5))
    plt.plot(x, y, label=r'$y = x^2 - x - 6$')
    plt.axhline(0, color='black', linewidth=1)
    plt.axvline(0, color='black', linewidth=1)
    plt.grid(True)
    
    # Приблизительные корни (пересечения с осью X)
    plt.plot([-2, 3], [0, 0], 'ro', label='Корни (x=-2, x=3)')
    
    plt.title('Упражнение 2: Корни уравнения')
    plt.legend()
    plt.show()

# ==========================================
# УПРАЖНЕНИЕ №3: Сложная функция (пример)
# ==========================================
def exercise_3():
    # Пример: y = log(x) * sin(x) + cos(x/2)
    x = np.linspace(0.1, 10, 500) # от 0.1, так как логарифм от 0 не существует
    y = np.log(x) * np.sin(x) + np.cos(x/2)
    
    plt.figure(figsize=(8, 5))
    plt.plot(x, y, label=r'$y = \ln(x) \cdot \sin(x) + \cos(x/2)$', color='purple')
    plt.grid(True)
    plt.title('Упражнение 3: График сложной функции')
    plt.legend()
    plt.show()

# ==========================================
# УПРАЖНЕНИЕ №4: График функции с eval() и xkcd
# ==========================================
def exercise_4():
    # В реальной программе раскомментируйте input(), 
    # но для теста возьмем готовую строку.
    # expr = input("Введите функцию от x (например, np.sin(x)): ")
    expr = "np.sin(x) * x" 
    
    x = np.linspace(-10, 10, 500)
    y = eval(expr)
    
    with plt.xkcd():
        plt.figure(figsize=(10, 5))
        plt.plot(x, y, label=f'$y = {expr}$')
        plt.title('Упражнение 4: Введенная функция')
        plt.grid(True)
        plt.legend()
        plt.show()

# ==========================================
# УПРАЖНЕНИЕ №5: Аппроксимация данных
# ==========================================
def exercise_5():
    x = np.array([1, 2, 3, 4, 5, 6])
    y = np.array([1, 1.42, 1.76, 2, 2.24, 2.5])
    y_err = np.array([0.1, 0.1, 0.1, 0.1, 0.1, 0.1])
    
    # Аппроксимация 1-й и 2-й степени
    p1, _ = np.polyfit(x, y, deg=1, cov=True)
    p2, _ = np.polyfit(x, y, deg=2, cov=True)
    f1 = np.poly1d(p1)
    f2 = np.poly1d(p2)
    
    x_fit = np.linspace(0, 7, 100)
    
    plt.figure(figsize=(10, 6))
    plt.errorbar(x, y, yerr=y_err, fmt='o', color='red', label='Данные', capsize=3)
    plt.plot(x_fit, f1(x_fit), 'g--', label='Линейная аппроксимация')
    plt.plot(x_fit, f2(x_fit), 'b-', label='Квадратичная аппроксимация')
    
    plt.title('Упражнение 5: Аппроксимация')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.grid(True)
    plt.legend()
    plt.show()

# ==========================================
# УПРАЖНЕНИЕ №6: Функция Вейерштрасса
# ==========================================
def exercise_6():
    # Функция Вейерштрасса: f(x) = sum( a^n * cos(b^n * pi * x) )
    # Параметры: a = 0.5, b = 3 (для фрактального вида)
    a = 0.5
    b = 3
    x = np.linspace(-2, 2, 2000)
    y = np.zeros_like(x)
    
    # Суммируем первые N членов ряда
    N = 50
    for n in range(N):
        y += (a**n) * np.cos((b**n) * np.pi * x)
    
    plt.figure(figsize=(12, 6))
    plt.plot(x, y, color='darkblue', linewidth=0.8)
    plt.title('Упражнение 6: Функция Вейерштрасса (фрактал)')
    plt.grid(True, alpha=0.5)
    plt.show()

# ==========================================
# ЗАПУСК
# ==========================================
if __name__ == "__main__":
    # Раскомментируйте нужное упражнение, чтобы посмотреть его
    # exercise_2()
    # exercise_3()
    # exercise_4()
    # exercise_5()
    exercise_6()
