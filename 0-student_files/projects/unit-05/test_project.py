import unittest
import project_starter


class TestUnit05Project(unittest.TestCase):
    def test_bastion_verifier(self):
        pw = ["root:x:0:0:root:/root:/bin/bash", "ops:x:1001:1001::/home/ops:/bin/bash"]
        sshd = "PermitRootLogin no\nPasswordAuthentication no\nPubkeyAuthentication yes\n"
        units = ["sshd.service loaded active running OpenSSH"]
        res = project_starter.verify_linux_bastion(pw, sshd, units)
        self.assertTrue(res["compliant"])


if __name__ == "__main__":
    unittest.main()
