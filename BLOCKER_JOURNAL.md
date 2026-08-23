# Assignment 1: Learning & Blocker Journal
* **Assigned Tool:** HMAC Webhook Verification
* **Target Timebox:** 4 hours | **Actual Time:** 2.5 hours

## Journal Entries
* **10:00 AM - Blocker:** Encountered TypeError when passing secret as string.
* **10:20 AM - Fix:** Converted secret to bytes before passing to hmac.new().
* **11:15 AM - Verification:** Successfully verified payload against calculated signature.