# Android physical-device release candidate

Baseline: integrated Android PR #89, commit 0faa02e4952ac7af924fb46e1f43db2b63fa570f.
Do not merge the older stacked Family implementation from PRs #93–96 on top:
the baseline has the newer two-gate Family client, release guards and API 26–32
Ed25519 compatibility. Keep the existing release signing and pilot signing
identities separate. No production or server change belongs in this branch.

Backend prerequisite: deployed HTTPS FastAPI at the approved host with account,
setup, Trusted Exit and Family routes. The route probe is read-only and does not
prove actual SMS delivery, guardian authority or pairing. Family requires device
consent naming the parent AND an operator-recorded guardian authority grant.

## Physical acceptance (spare devices first; actual pilot, not debug)
- Verify APK SHA-256 and stable pilot certificate; install and open; verify version.
- Confirm no fake/test mode; verify a real contact SMS, wrong/expired code rejection,
  retry/rate-limit behavior and successful verification.
- Start a short scheduled BRICK period only after testing emergency access and
  recovery. Check normal end, early exit with a real approved code, backgrounding,
  screen off, restart and offline behavior. Never test a long lock first.
- Check the screen transition at series completion: no repeated redraw or flicker.
- Pair a second device over Wi-Fi without a SIM: create one-time invitation,
  named-parent child consent, operator approval, link, list, revoke, replay rejection.
  No authority grant or different parent must not link the device.
- Check API 26–32 and 33+ device identity persistence across restart/update where
  physical devices are available. No assumption of kiosk/device-owner privileges.
- Record device model, Android version, APK version, expected/actual and PASS/FAIL.
  Redact phone numbers, tokens, codes, account identifiers and screenshots.

Do not upload to RuStore until the physical acceptance and real delivery tests pass.
For RuStore use the existing owner upload key, verify certificate and versionCode
against the existing listing. Pilot key is not the RuStore key.
