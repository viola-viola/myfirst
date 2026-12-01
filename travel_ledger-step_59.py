# === Stage 59: Добавь диагностику производительности основных операций ===
# Project: TravelLedger
def perf_diag(db):
    routes = db["routes"]
    bookings = db["bookings"]
    docs = db["docs"]
    budget = db["budget"]
    start = time.perf_counter()
    for r in routes:
        db["idx"]["route"][r["id"]] = r["id"]
    for b in bookings:
        key = (b["route_id"], b["date"])
        db["idx"]["booking"][key] = b["id"]
        db["idx"]["booking_by_id"][b["id"]] = key
    for d in docs:
        db["idx"]["doc"][d["booking_id"]] = d["id"]
    for i in range(1, budget["max"] + 1):
        budget["spent"][i] = budget["spent"].get(i, 0)
    db["idx"]["route"].clear(); db["idx"]["booking"].clear()
    db["idx"]["booking_by_id"].clear(); db["idx"]["doc"].clear()
    budget["spent"].clear()
    end = time.perf_counter()
    print(f"TravelLedger: диагностика за {end - start:.6f} сек, "
          f"маршрутов={len(routes)}, бронирований={len(bookings)}, "
          f"документов={len(docs)}")
