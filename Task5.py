import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque
import copy


class Node:
    def __init__(self, key, color="#000000"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())  # Унікальний ідентифікатор для NetworkX


def generate_color(step, total_steps):
    """Генерує HEX-колір, плавно змінюючи відтінок від темного до світлого."""
    # Початковий колір: Темно-синій (наприклад, #122040)
    base_r, base_g, base_b = 18, 32, 64
    # Кінцевий колір: Світло-блакитний (наприклад, #89C4F4)
    end_r, end_g, end_b = 137, 196, 244

    if total_steps <= 1:
        ratio = 1
    else:
        ratio = step / (total_steps - 1)

    r = int(base_r + (end_r - base_r) * ratio)
    g = int(base_g + (end_g - base_g) * ratio)
    b = int(base_b + (end_b - base_b) * ratio)

    return f"#{r:02X}{g:02X}{b:02X}"


def count_nodes_iterative(root):
    """Ітеративний підрахунок кількості вузлів для правильного розподілу кольорів."""
    if not root:
        return 0
    count = 0
    stack = [root]
    while stack:
        node = stack.pop()
        count += 1
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return count


def dfs_iterative(root):
    """Обхід дерева в глибину (DFS) за допомогою стека."""
    if not root:
        return
    total_steps = count_nodes_iterative(root)
    stack = [root]
    visited = set()
    step = 0

    while stack:
        node = stack.pop()
        if node.id not in visited:
            # Присвоюємо унікальний колір залежно від кроку
            node.color = generate_color(step, total_steps)
            visited.add(node.id)
            step += 1

            # В стек першим додаємо правого нащадка,
            # щоб лівий був витягнутий (pop) першим (LIFO)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)


def bfs_iterative(root):
    """Обхід дерева в ширину (BFS) за допомогою черги."""
    if not root:
        return
    total_steps = count_nodes_iterative(root)
    queue = deque([root])
    visited = set()
    step = 0

    while queue:
        node = queue.popleft()
        if node.id not in visited:
            # Присвоюємо унікальний колір залежно від кроку
            node.color = generate_color(step, total_steps)
            visited.add(node.id)
            step += 1

            # У чергу (FIFO) елементи додаються зліва направо
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)


def draw_tree(tree_root, title="Бінарне дерево"):
    """Нерекурсивна побудова та візуалізація графа за допомогою NetworkX."""
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}

    # Використовуємо чергу для нерекурсивної обробки координат
    queue = deque([(tree_root, 0, 0, 1)])  # node, x, y, layer

    while queue:
        node, x, y, layer = queue.popleft()
        tree.add_node(node.id, color=node.color, label=node.val)

        if node.left:
            tree.add_edge(node.id, node.left.id)
            l = x - 1 / 2**layer
            pos[node.left.id] = (l, y - 1)
            queue.append((node.left, l, y - 1, layer + 1))

        if node.right:
            tree.add_edge(node.id, node.right.id)
            r = x + 1 / 2**layer
            pos[node.right.id] = (r, y - 1)
            queue.append((node.right, r, y - 1, layer + 1))

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    plt.title(title)
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2000,
        node_color=colors,
        font_color="white",
        font_weight="bold",
        font_size=12,
    )
    plt.show()


if __name__ == "__main__":
    # Створюємо тестове дерево
    root = Node(0)
    root.left = Node(1)
    root.right = Node(2)
    root.left.left = Node(3)
    root.left.right = Node(4)
    root.right.left = Node(5)
    root.right.right = Node(6)

    # Робимо глибокі копії дерева, щоб обходи не перезаписували кольори один одного
    root_dfs = copy.deepcopy(root)
    root_bfs = copy.deepcopy(root)

    # 1. Візуалізація обходу в глибину (DFS)
    dfs_iterative(root_dfs)
    draw_tree(root_dfs, "Обхід у глибину (DFS) - Від темного до світлого")

    # 2. Візуалізація обходу в ширину (BFS)
    bfs_iterative(root_bfs)
    draw_tree(root_bfs, "Обхід у ширину (BFS) - Від темного до світлого")
