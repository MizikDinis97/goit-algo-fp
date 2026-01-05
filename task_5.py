import uuid
from collections import deque

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="#1296F0"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color          # колір вузла (RGB)
        self.id = str(uuid.uuid4())  # унікальний ідентифікатор для графа


# малювання дерева

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """
    Рекурсивно додає ребра та вузли  в граф NetworkX.
    (Обмеження "без рекурсії" стосується обходу, а не побудови графа.)
    """
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left:
            graph.add_edge(node.id, node.left.id)
            lx = x - 1 / 2 ** layer
            pos[node.left.id] = (lx, y - 1)
            add_edges(graph, node.left, pos, x=lx, y=y - 1, layer=layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)
            rx = x + 1 / 2 ** layer
            pos[node.right.id] = (rx, y - 1)
            add_edges(graph, node.right, pos, x=rx, y=y - 1, layer=layer + 1)

    return graph


def draw_tree(tree_root, title="Бінарне дерево"):
    """
    Малює бінарне дерево з використанням NetworkX і matplotlib.
    Колір вузлів береться з node.color (HEX).
    """
    if tree_root is None:
        print("Дерево порожнє")
        return

    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    add_edges(tree, tree_root, pos)

    colors = [data["color"] for _, data in tree.nodes(data=True)]
    labels = {node_id: data["label"] for node_id, data in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
        font_size=10
    )
    plt.title(title)
    plt.show()


# генерація кольорів

def hex_to_rgb(hex_color):
    """
    Перетворення кольору з формату "#RGB"
    """
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb):
    """
    Перетворення (R, G, B) у рядок "#RGB".
    """
    return "#{:02X}{:02X}{:02X}".format(*rgb)


def generate_gradient_colors(n, start_color="#003366", end_color="#99CCFF"):
    """
    Генерує n кольорів від темного до світлого.
    """
    if n <= 0:
        return []

    start_rgb = hex_to_rgb(start_color)
    end_rgb = hex_to_rgb(end_color)

    colors = []
    for i in range(n):
        t = i / max(1, n - 1)  
        r = int(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * t)
        g = int(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * t)
        b = int(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * t)
        colors.append(rgb_to_hex((r, g, b)))

    return colors


# обходи без рекурсії

def dfs_iterative(root):
    """
    Обхід у глибину (DFS) ітеративно, з використанням стека.
    Повертає список вузлів у порядку відвідування.
    """
    if root is None:
        return []

    stack = [root]
    order = []

    while stack:
        node = stack.pop()
        order.append(node)

        # Щоб спочатку обробити left, а потім right, у стек додаємо у зворотному порядку
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return order


def bfs_iterative(root):
    """
    Обхід у ширину (BFS) ІТЕРАТИВНО, з використанням ЧЕРГИ.
    Повертає список вузлів у порядку відвідування.
    """
    if root is None:
        return []

    queue = deque([root])
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return order


def color_by_order(order):
    """
    Присвоює вузлам унікальні кольори згідно з порядком обходу:
    перший — найтемніший, останній — найсвітліший.
    """
    n = len(order)
    colors = generate_gradient_colors(n)

    for node, color in zip(order, colors):
        node.color = color


# побудови дерева

def build_example_tree():
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    return root


# main
if __name__ == "__main__":
    # Створю дерево 
    root = build_example_tree()

    # Обхід у глибину DFS, стек, без рекурсії
    dfs_order = dfs_iterative(root)
    color_by_order(dfs_order)
    print("Порядок обходу DFS:", [node.val for node in dfs_order])
    draw_tree(root, title="Обхід у глибину (DFS)")

    # Обхід у ширину BFS, черга, без рекурсії
    # Щоб не змішувались кольори, можна або побудувати дерево заново,
    # або просто перефарбувати ті ж самі вузли в іншому порядку:
    bfs_order = bfs_iterative(root)
    color_by_order(bfs_order)
    print("Порядок обходу BFS:", [node.val for node in bfs_order])
    draw_tree(root, title="Обхід у ширину (BFS)")
