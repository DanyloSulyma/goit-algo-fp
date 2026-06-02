import turtle


def draw_pythagoras_tree(t, branch_length, level):
    """
    Рекурсивна функція для малювання дерева Піфагора.

    :param t: об'єкт Turtle для малювання
    :param branch_length: поточна довжина гілки
    :param level: поточний рівень рекурсії
    """
    if level == 0:
        return

    # Малюємо поточну гілку
    t.forward(branch_length)

    # Повертаємо ліворуч і малюємо ліве піддерево
    t.left(45)
    draw_pythagoras_tree(t, branch_length * 0.7, level - 1)

    # Повертаємо праворуч (на 90 градусів, щоб компенсувати попередній поворот)
    # і малюємо праве піддерево
    t.right(90)
    draw_pythagoras_tree(t, branch_length * 0.7, level - 1)

    # Повертаємось у початкове положення та кут для коректного малювання наступних гілок
    t.left(45)
    t.backward(branch_length)


def main():
    # Отримуємо рівень рекурсії від користувача
    try:
        recursion_level = int(input("Введіть рівень рекурсії (рекомендовано 5-10): "))
    except ValueError:
        print("Помилка: потрібно ввести ціле число.")
        return

    # Налаштування вікна та "черепашки"
    screen = turtle.Screen()
    screen.title(f"Фрактал: Дерево Піфагора (Рівень {recursion_level})")
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.speed("fastest")  # Максимальна швидкість малювання
    t.color("brown")
    t.pensize(2)

    # Розміщуємо черепашку внизу екрана, щоб дерево росло вгору
    t.left(90)
    t.penup()
    t.goto(0, -250)
    t.pendown()

    # Початкова довжина стовбура
    initial_length = 100

    # Запуск рекурсії
    draw_pythagoras_tree(t, initial_length, recursion_level)

    # Залишаємо вікно відкритим до кліку
    screen.exitonclick()


if __name__ == "__main__":
    main()
