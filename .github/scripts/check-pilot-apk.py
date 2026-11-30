"""Fail-closed inspection of a pilot APK; no network and no secret inputs."""
import re
import sys
from zipfile import ZipFile

FORBIDDEN = (
    b"FakeTrustedExitBackend", b"DebugCodeSmsService", b"SimulatedSmsService",
    b"DeviceChallengeVault", b"MockSmsProvider", b"mama_fake_exit_server",
    b"https://example.invalid", b"http://localhost",
)


def check(path, expected_url):
    if not expected_url.startswith("https://"):
        raise ValueError("Expected pilot endpoint must be HTTPS")
    with ZipFile(path) as apk:
        names = apk.namelist()
        dex_names = [n for n in names if re.fullmatch(r"classes[0-9]*\.dex", n)]
        if "classes.dex" not in dex_names or len(dex_names) != len(set(dex_names)):
            raise ValueError("Missing or duplicate primary DEX")
        found_url = False
        for name in dex_names:
            dex = apk.read(name)
            if not dex.startswith(b"dex\n"):
                raise ValueError("Invalid DEX header")
            for marker in FORBIDDEN:
                if marker in dex:
                    raise ValueError("Test-only marker in pilot DEX: " + marker.decode())
            found_url |= expected_url.encode() in dex
        if not found_url:
            raise ValueError("Expected HTTPS endpoint missing from pilot DEX")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: check-pilot-apk.py APK HTTPS_URL")
    check(sys.argv[1], sys.argv[2])
    print("Pilot DEX marker and HTTPS endpoint check: PASS")
