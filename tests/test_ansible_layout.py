import unittest
from pathlib import Path
from nbrain_ansible_check import verify_collection_layout


class TestAnsibleCollection(unittest.TestCase):
    def test_galaxy_and_roles_exist(self):
        root = Path(__file__).resolve().parent.parent
        self.assertTrue(verify_collection_layout(root))
        tasks = (root / "roles/nca_ecc2_hardening/tasks/main.yml").read_text(encoding="utf-8")
        self.assertIn("PermitRootLogin no", tasks)


if __name__ == "__main__":
    unittest.main()
