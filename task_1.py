class Node:
    """Вузол однозв'язного списку."""
    def __init__(self, value):
        self.value = value
        self.next = None


class SinglyLinkedList:
    """Клас однозв'язного списку з базовими операціями."""
    def __init__(self):
        self.head = None

    def append(self, value):
        """Додає елемент у кінець списку."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def from_iterable(self, iterable):
        """Заповнити список значеннями з ітерабельного об'єкта."""
        self.head = None
        for value in iterable:
            self.append(value)

    def to_list(self):
        """Повернути Python-список значень (для перевірки / дебагу)."""
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result

    def print(self):
        """Вивести список у зручному вигляді."""
        current = self.head
        while current is not None:
            print(current.value, end=" -> ")
            current = current.next
        print("None")


# ФУНКЦІЯ РЕВЕРСУВАННЯ ОДНОЗВ'ЯЗНОГО СПИСКУ
def reverse_list(head: Node) -> Node:
    """
    Реверсує однозв'язний список, змінюючи посилання між вузлами.
    Повертає нову голову списку.
    Складність: O(n) за часом, O(1) за пам'яттю.
    """
    prev = None
    current = head

    while current is not None:
        next_node = current.next   # зберігаємо посилання на наступний вузол
        current.next = prev        # розвертаємо стрілку
        prev = current             # зсуваємо prev вперед
        current = next_node        # переходимо до наступного вузла

    return prev  # новий head (колишній хвіст)


# СОРТУВАННЯ ВСТАВКАМИ ДЛЯ ОДНОЗВ'ЯЗНОГО СПИСКУ
def insertion_sort_list(head: Node) -> Node:
    """
    Сортує однозв'язний список методом вставок.
    Повертає новий head відсортованого списку.
    Ідея:
      - будуємо новий відсортований список
      - послідовно вставляємо кожен вузол на потрібну позицію
    Складність: O(n^2) у гіршому випадку.
    """
    if head is None or head.next is None:
        return head  # 0 або 1 елемент — вже відсортовано

    dummy = Node(0)  # фіктивний вузол перед відсортованим списком

    current = head
    while current is not None:
        next_current = current.next  # запам'ятовуємо наступний вузол

        # шукаємо місце для вставки current у відсортованій частині
        prev_sorted = dummy
        while prev_sorted.next is not None and prev_sorted.next.value < current.value:
            prev_sorted = prev_sorted.next

        # вставляємо current між prev_sorted і prev_sorted.next
        current.next = prev_sorted.next
        prev_sorted.next = current

        # переходимо до наступного вузла невідсортованої частини
        current = next_current

    return dummy.next


# ОБ'ЄДНАННЯ ДВОХ ВІДСОРТОВАНИХ ОДНОЗВ'ЯЗНИХ СПИСКІВ
def merge_sorted_lists(l1: Node, l2: Node) -> Node:
    """
    Об'єднує два відсортовані однозв'язні списки в один відсортований список.
    Повертає head нового списку.
    Вузли не копіюються, а перев'язуються.
    Складність: O(n + m), де n та m — довжини списків.
    """
    dummy = Node(0)
    tail = dummy

    a = l1
    b = l2

    while a is not None and b is not None:
        if a.value <= b.value:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next

    # якщо щось залишилось у одному зі списків — просто причіпляємо
    if a is not None:
        tail.next = a
    elif b is not None:
        tail.next = b

    return dummy.next


# ДЕМОНСТРАЦІЯ РОБОТИ
if __name__ == "__main__":
    # Реверсування
    print("=== Реверсування однозв'язного списку ===")
    sll = SinglyLinkedList()
    sll.from_iterable([1, 2, 3, 4, 5])
    print("Початковий список:")
    sll.print()

    sll.head = reverse_list(sll.head)
    print("Після реверсу:")
    sll.print()

    # Сортування вставками
    print("\n=== Сортування вставками ===")
    sll2 = SinglyLinkedList()
    sll2.from_iterable([4, 1, 5, 3, 2])
    print("Несортований список:")
    sll2.print()

    sll2.head = insertion_sort_list(sll2.head)
    print("Відсортований список (insertion sort):")
    sll2.print()

    # Об'єднання двох відсортованих списків
    print("\n=== Об'єднання двох відсортованих списків ===")
    l1 = SinglyLinkedList()
    l2 = SinglyLinkedList()
    l1.from_iterable([1, 3, 5, 7])
    l2.from_iterable([2, 4, 6, 8])

    print("Список 1:")
    l1.print()
    print("Список 2:")
    l2.print()

    merged_head = merge_sorted_lists(l1.head, l2.head)
    merged_list = SinglyLinkedList()
    merged_list.head = merged_head

    print("Об'єднаний відсортований список:")
    merged_list.print()
