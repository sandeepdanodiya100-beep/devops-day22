import unittest
from app import check_server


class TestServerHealth(unittest.TestCase):

    def test_server_is_healthy(self):
        result = check_server()
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
