import unittest


def bubble_sort(array: list[float]) -> list[float]:
    """Сортировка списка методом пузырька по возрастанию."""
    length = len(array)
    for bypass in range(1, length):
        for k in range(length - bypass):
            if array[k] > array[k + 1]:
                array[k], array[k + 1] = array[k + 1], array[k]
    return array


class TestBubbleSort(unittest.TestCase):
    """Тестируем функцию bubble_sort."""

    def test_int_float(self):
        # С несортированным списком чисел
        call = bubble_sort([1.5, 4.3, 2.67, 0])
        result = [0, 1.5, 2.67, 4.3]
        self.assertEqual(
            call, result, "Функция bubble_sort некорректно работает со списком чисел"
        )

    def test_empty(self):
        # С пустым списком
        call = bubble_sort([])
        result = []
        self.assertEqual(
            call, result, "Функция bubble_sort некорректно работает с пустым списком"
        )
