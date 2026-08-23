# Assignment 2: Scope Delta Analysis

## Architectural Changes
* **Dropped:** 5-minute periodic polling loop (poller.py).
* **Added:** HTTP Webhook Receiver (webhook_service.py) listening on port 8080.
* **Modified:** Cache storage schema includes real-time timestamp pushed by warehouse.

## Regression Check Line
* Verified inventory_cache.json reflects real-time stock within 5ms on HTTP POST.