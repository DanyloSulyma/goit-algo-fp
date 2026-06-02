class Node:
    """Клас для представлення вузла однозв'язного списку."""

    def __init__(self, data=0):
        self.data = data
        self.next = None


class LinkedList:
    """Клас для керування однозв'язним списком."""

    def __init__(self):
        self.head = None

    def append(self, data):
        """Додає новий елемент в кінець списку."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return

        last_node = self.head
        while last_node.next:
            last_node = last_node.next
        last_node.next = new_node  # type: ignore

    def display(self):
        """Повертає список у вигляді масиву для зручного виводу."""
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements

    # 1. Функція реверсування списку
    def reverse(self):
        """Реверсує однозв'язний список, змінюючи посилання між вузлами."""
        prev = None
        current = self.head
        while current:
            next_node = current.next  # Зберігаємо посилання на наступний вузол
            current.n ext = prev  # type: ignore # Змінюємо напрямок вказівника
            prev = current  # Зсуваємо prev на поточний вузол
            current = next_node  # Переходимо до наступного вузла
        self.head = prev


# 2. Функція об'єднання двох відсортованих списків
def merge_sorted_lists(l1_head, l2_head):
    """Об'єднує два відсортовані списки в один і повертає head нового списку."""
    dummy = Node(0)  # Фіктивний вузол для зручності
    tail = dummy

    while l1_head and l2_head:
        if l1_head.data <= l2_head.data:
            tail.next = l1_head
            l1_head = l1_head.next
        else:
            tail.next = l2_head
            l2_head = l2_head.next
        tail = tail.next

    # Додаємо залишки (якщо один зі списків довший)
    tail.next = l1_head if l1_head else l2_head

    return dummy.next


# 3. Алгоритм сортування злиттям (Merge Sort)
def get_middle(head):
    """Допоміжна функція для знаходження середини списку (метод швидкого і повільного вказівників)."""
    if not head:
        return head
    slow = head
    fast = head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow


def merge_sort(head):
    """Рекурсивне сортування злиттям для однозв'язного списку."""
    # Базовий випадок: якщо список порожній або має лише 1 елемент
    if not head or not head.next:
        return head

    # Знаходимо середину списку
    mid = get_middle(head)
    next_to_mid = mid.next
    mid.next = None  # Розриваємо список на дві частини

    # Рекурсивно сортуємо обидві половини
    left = merge_sort(head)
    right = merge_sort(next_to_mid)

    # Зливаємо відсортовані половини
    return merge_sorted_lists(left, right)


def sort_linked_list(llist):
    """Обгортка для сортування об'єкта класу LinkedList."""
    llist.head = merge_sort(llist.head)


if __name__ == "__main__":
    print("--- 1. Реверсування списку ---")
    llist = LinkedList()
    for val in [1, 2, 3, 4, 5]:
        llist.append(val)
    print("Оригінальний список:", llist.display())
    llist.reverse()
    print("Реверсований список:", llist.display())

    print("\n--- 2. Сортування списку (Merge Sort) ---")
    unsorted_list = LinkedList()
    for val in [34, 12, 5, 89, 2]:
        unsorted_list.append(val)
    print("Несортований список:", unsorted_list.display())
    sort_linked_list(unsorted_list)
    print("Відсортований список:", unsorted_list.display())

    print("\n--- 3. Об'єднання двох відсортованих списків ---")
    list1 = LinkedList()
    for val in [1, 3, 5, 7]:
        list1.append(val)

    list2 = LinkedList()
    for val in [2, 4, 6, 8, 10]:
        list2.append(val)

    print("Список 1:", list1.display())
    print("Список 2:", list2.display())

    # Зливаємо списки
    merged_head = merge_sorted_lists(list1.head, list2.head)

    # Створюємо новий об'єкт списку для виводу результату
    merged_list = LinkedList()
    merged_list.head = merged_head
    print("Об'єднаний список:", merged_list.display())
