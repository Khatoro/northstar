# DEPRECATED: Polling model killed on Day 4 in favor of webhook push model
import time, json, datetime

def fetch_warehouse_stock():
    print(f"[{datetime.datetime.now().strftime("%H:%M:%S")}] Polling Warehouse API...")
    return {
        "SKU-BOOTS-09": {"in_stock": True, "quantity": 18},
        "SKU-COAT-M": {"in_stock": False, "next_restock": "2026-09-01"}
    }

if __name__ == "__main__":
    print(fetch_warehouse_stock())