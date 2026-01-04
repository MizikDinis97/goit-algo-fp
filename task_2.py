import turtle

def draw_tree(branch_length, level):
    """
    Рекурсивна функція для побудови дерева Піфагора
    """
    if level == 0:
        return

    turtle.forward(branch_length)

    turtle.left(45)
    draw_tree(branch_length * 0.7, level - 1)

    turtle.right(90)
    draw_tree(branch_length * 0.7, level - 1)

    turtle.left(45)
    turtle.backward(branch_length)


while True:
    try:
        level = int(input("Введіть рівень рекурсії (рекомендовано 5-10): "))
        if level >= 1:
            break
        print("Введіть число ≥ 1")
    except ValueError:
        print("Це має бути ціле число!")


def main():

    turtle.speed(0)
    turtle.left(90)
    turtle.penup()
    turtle.goto(0, -250)
    turtle.pendown()
    turtle.color("green")
    turtle.hideturtle()

    draw_tree(100, level)

    turtle.done()


if __name__ == "__main__":
    main()