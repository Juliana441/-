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
    plt.axhline(0, color='black', linewidth=1) # Ось X
    plt.axvline(0, color='black', linewidth=1) # Ось Y
    plt.grid(True)
    
    # Приблизительные корни (пересечения с осью X)
    # По графику видно, что корни около -2 и 3
    plt.plot([-2, 3], [0, 0], 'ro', label='Корни (x=-2, x=3)')
    
    plt.title('Упражнение 2: Корни уравнения')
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
    
    # Безопасный eval (только для учебных целей!)
    y = eval(expr)
    
    # Эффект "рисование от руки"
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
    # Данные из примера
    x = np.array([1, 2, 3, 4, 5, 6])
    y = np.array([1, 1.42, 1.76, 2, 2.24, 2.5])
    
    # Погрешности (можно задать вручную или взять из эксперимента)
    y_err = np.array([0.1, 0.1, 0.1, 0.1, 0.1, 0.1])
    
    # Аппроксимация многочленом 1-й степени (линейная)
    p1, v1 = np.polyfit(x, y, deg=1, cov=True)
    f1 = np.poly1d(p1)
    
    # Аппроксимация многочленом 2-й степени (квадратичная)
    p2, v2 = np.polyfit(x, y, deg=2, cov=True)
    f2 = np.poly1d(p2)
    
    x_fit = np.linspace(0, 7, 100)
    
    plt.figure(figsize=(10, 6))
    plt.errorbar(x, y, yerr=y_err, fmt='o', color='red', label='Данные с погрешностями', capsize=3)
    plt.plot(x_fit, f1(x_fit), 'g--', label='Линейная аппроксимация')
    plt.plot(x_fit, f2(x_fit), 'b-', label='Квадратичная аппроксимация')
    
    plt.title('Упражнение 5: Аппроксимация данных')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.grid(True)
    plt.legend()
    plt.show()

# Запуск всех упражнений (раскомментируйте нужное)
if __name__ == "__main__":
    # exercise_2()
    # exercise_4()
    exercise_5()
