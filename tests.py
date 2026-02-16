# tests.py
import unittest
from datetime import datetime
from time import sleep

from code import service_100


class TestTimeService(unittest.TestCase):

    def test_a_time_is_running_out(self):
        first_time = service_100()
        sleep(1)
        second_time = service_100()
        self.assertNotEqual(first_time, second_time)

    def test_b_result_is_datetime(self): 
        result = service_100()
        self.assertIsInstance(result, datetime)


unittest.main()  # Запуск тестов.

# def service_100(current_time=datetime.now()):
#     """Возвращает текущее время."""
#     return current_time
# В выводе видно, что время, возвращаемое функцией не изменилось. Хотя
# прошла секунда — на это указывает время выполнения тестов. Причина в
# том, что если в параметрах функции в качестве значения по умолчанию стоит
# вызов функции, то она вызывается лишь единожды — в момент импорта модуля.
# Это значение запоминается, и потом при вызове функции будет возвращаться
# всегда одно и то же значение.