import unittest
import lab


class TestUnit05Lab(unittest.TestCase):
    def test_passwd_audit(self):
        rows = [
            "root:x:0:0:root:/root:/bin/bash",
            "svc_web:x:998:998::/var/www:/sbin/nologin",
            "backdoor:x:0:0::/tmp:/bin/sh",
            "ops:x:1001:1001::/home/ops:/bin/bash",
        ]
        res = lab.audit_passwd_accounts(rows)
        self.assertEqual(res["uid_zero_users"], ["backdoor", "root"])
        self.assertEqual(res["interactive_shell_users"], ["backdoor", "ops", "root"])

    def test_sshd_hardening(self):
        weak = "PermitRootLogin yes\nPasswordAuthentication yes\nMaxAuthTries 6\n"
        self.assertFalse(lab.audit_sshd_config(weak)["hardened"])
        strong = "PermitRootLogin no\nPasswordAuthentication no\nPubkeyAuthentication yes\nMaxAuthTries 3\n"
        self.assertTrue(lab.audit_sshd_config(strong)["hardened"])

    def test_systemd_units(self):
        lines = [
            "sshd.service loaded active running OpenSSH Daemon",
            "nginx.service loaded failed failed Web Proxy",
        ]
        res = lab.parse_systemd_units(lines)
        self.assertEqual(res["active_running"], ["sshd.service"])
        self.assertEqual(res["failed_units"], ["nginx.service"])

    def test_process_triage(self):
        procs = [{"pid": 120, "cpu_pct": 12.0}, {"pid": 340, "cpu_pct": 94.5}, {"pid": 210, "cpu_pct": 81.0}]
        top = lab.triage_high_cpu_processes(procs, 80.0)
        self.assertEqual([p["pid"] for p in top], [340, 210])


if __name__ == "__main__":
    unittest.main()
