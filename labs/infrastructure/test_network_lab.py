import unittest
from network_lab import CASES, diagnose, subnet_details


class NetworkLabTests(unittest.TestCase):
    def test_subnet(self):
        data = subnet_details("192.0.2.20/24", "192.0.2.1")
        self.assertEqual(data["network"], "192.0.2.0/24")
        self.assertEqual(data["mask"], "255.255.255.0")
        self.assertEqual(data["usable_hosts"], 254)
        self.assertEqual(data["first_host"], "192.0.2.1")
        self.assertEqual(data["last_host"], "192.0.2.254")
        self.assertTrue(data["gateway_valid"])

    def test_smaller_network(self):
        data = subnet_details("192.0.2.65/26", "192.0.2.126")
        self.assertEqual(data["network"], "192.0.2.64/26")
        self.assertEqual(data["usable_hosts"], 62)
        self.assertTrue(data["gateway_valid"])

    def test_invalid_gateway(self):
        for gateway in ["192.0.2.0", "192.0.2.255", "192.0.2.20", "198.51.100.1"]:
            with self.subTest(gateway=gateway):
                self.assertFalse(subnet_details("192.0.2.20/24", gateway)["gateway_valid"])

    def test_invalid_host(self):
        for address in ["192.0.2.0/24", "192.0.2.255/24", "192.0.2.20/31"]:
            with self.subTest(address=address):
                with self.assertRaises(ValueError):
                    subnet_details(address, "192.0.2.1")

    def test_all_scenarios(self):
        expected = {
            "healthy": "Sample checks passed",
            "dns-failure": "Possible name resolution problem",
            "gateway-mismatch": "Gateway configuration mismatch",
            "link-down": "Link unavailable",
            "service-unreachable": "Service path needs investigation",
        }
        for name, finding in expected.items():
            with self.subTest(case=name):
                self.assertEqual(diagnose(CASES[name])["finding"], finding)

    def test_gateway_unreachable(self):
        case = {**CASES["healthy"], "gateway_reachable": False}
        self.assertEqual(diagnose(case)["finding"], "Local gateway unreachable")

    def test_link_precedence(self):
        case = {**CASES["dns-failure"], "link": "down"}
        self.assertEqual(diagnose(case)["finding"], "Link unavailable")


if __name__ == "__main__":
    unittest.main()
