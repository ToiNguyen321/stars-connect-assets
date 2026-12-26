"""Offline v1 policy tests. Run from the assets repo root."""
import unittest
from check_policy import validate, ZERO

URL = "https://danikcn.github.io/stars-connect-assets/downloads/Stars-Connect-Android.apk"


class Policy(unittest.TestCase):
    def test_default(self):
        validate({})
        validate({"schemaVersion":1})
        with self.assertRaises(ValueError):
            validate({"schemaVersion":2})

    def test_silent(self):
        validate({"update":{"android":{"latest":"1.0.0","url":URL}}})

    def test_thresholds(self):
        for low, prompt in [(ZERO,"0.2.0"),("0.2.0","0.2.0"),("0.2.0","0.9.0")]:
            validate({"update":{"android":dict(minimum=low,recommended=prompt,latest="0.10.0",url=URL)}})

    def test_invalid(self):
        for r in [dict(recommended="2.0.0",latest="1.0.0",url=URL),dict(latest="1.0.0",url="http://example.org")]:
            with self.assertRaises(ValueError):
                validate({"update":{"android":r}})

    def test_rules(self):
        validate({"features":{"mapDownload":dict(enabled=True,minVersion="0.1.1",excludeVersions=["0.1.2"])}})
        with self.assertRaises(ValueError):
            validate({"features":{"mapDownload":{"enabled":"false"}}})


if __name__=="__main__":
    unittest.main()
