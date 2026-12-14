"""Practice data of the Data Engineering for AI internship (CareerByteCode). Plain Python 3, nothing to install.
Every set (1-20) is another small business with 3 raw sources, like real life: orders.csv (from the shop's billing app),
products.json (from the catalogue) and events.jsonl (from the website), with the usual mess in them. batch=2 gives the
next day's new and changed rows (for incremental loads). Made from the set number, so everyone gets the same rows."""
import csv, io, json, os, random

SHOPS = [("Anna Bakery", "Chennai", ["Bread", "Cakes", "Cookies", "Drinks"]), ("Kumar Mobiles", "Madurai", ["Phones", "Covers", "Chargers", "Repairs"]),
         ("Green Leaf Cafe", "Bengaluru", ["Coffee", "Tea", "Snacks", "Meals"]), ("Sri Textiles", "Coimbatore", ["Sarees", "Shirts", "Kids", "Towels"]),
         ("Book Nook", "Pune", ["Novels", "Exam books", "Kids books", "Stationery"]), ("Fresh Mart", "Hyderabad", ["Vegetables", "Fruits", "Dairy", "Rice"]),
         ("Spark Electricals", "Kochi", ["Bulbs", "Fans", "Wires", "Switches"]), ("Glow Salon", "Mumbai", ["Haircut", "Facial", "Colour", "Spa"]),
         ("Fit Zone", "Delhi", ["Passes", "Training", "Supplements", "Gear"]), ("Paws Pet Store", "Jaipur", ["Dog food", "Cat food", "Toys", "Grooming"]),
         ("Toy Planet", "Lucknow", ["Puzzles", "Dolls", "Cars", "Board games"]), ("Sweet Spot", "Kolkata", ["Rasgulla", "Sandesh", "Laddu", "Namkeen"]),
         ("Print Hub", "Ahmedabad", ["Copies", "Banners", "Cards", "Binding"]), ("Cycle World", "Mysuru", ["Cycles", "Parts", "Repairs", "Helmets"]),
         ("Herbal Care", "Trichy", ["Medicines", "Herbal", "Baby care", "Devices"]), ("Pizza Corner", "Chandigarh", ["Pizza", "Sides", "Drinks", "Desserts"]),
         ("Shoe Box", "Indore", ["Sports", "Formal", "Sandals", "Socks"]), ("Craft Studio", "Goa", ["Paints", "Canvas", "Brushes", "Classes"]),
         ("Tech Fix", "Vizag", ["Repairs", "RAM", "SSD", "Cleaning"]), ("Flower Bay", "Puducherry", ["Bouquets", "Garlands", "Plants", "Decoration"])]
WORDS = ["fresh", "best", "classic", "premium", "small", "large", "family", "special", "daily", "gift"]


def shop(s):
    s = max(1, min(20, int(s))); n, c, cats = SHOPS[s - 1]
    return {"set": s, "biz": n, "city": c, "kind": "small business", "cats": cats}


def products(s):
    sh = shop(s); r = random.Random(600 + sh["set"]); out = []
    for i in range(1, 25):
        cat = sh["cats"][(i - 1) % 4]; w = WORDS[r.randint(0, 9)]
        out.append({"id": f"P{i:03d}", "name": f"{w.title()} {cat} {i}", "category": cat, "price": 40 + 15 * r.randint(1, 20),
                    "desc": f"{w.title()} {cat.lower()} from {sh['biz']}, {sh['city']}. Good for {['home', 'parties', 'gifts', 'daily use'][r.randint(0, 3)]}."})
    out.append(dict(out[3]))                     # the catalogue exported one product twice
    out[10]["price"] = None                      # and one has no price yet
    return out


def orders_csv(s, batch=1):
    sh = shop(s); r = random.Random(700 + 10 * sh["set"] + batch)
    rows = [["order_id", "product_id", "qty", "amount", "updated_at"]]
    base = 0 if batch == 1 else 120
    n = 120 if batch == 1 else 30
    for i in range(1, n + 1):
        oid = base + i; pid = f"P{r.randint(1, 24):03d}"; q = r.randint(1, 4)
        day = 1 if batch == 1 else 2
        rows.append([str(oid), pid, str(q), str(q * (40 + 15 * r.randint(1, 20))), f"2026-12-0{day} {8 + i % 12:02d}:{i % 60:02d}:00"])
    if batch == 1:
        rows.append(list(rows[5]))                                    # a duplicate row
        rows[9][2] = "two"                                            # a bad number
        rows[14][1] = "P999"                                          # a product that does not exist
        rows[20][3] = ""                                              # a missing amount
    else:
        pid7 = rows[3][1] if rows[3][1] != "P011" else "P012"
        rows.append(["7", pid7, "9", "999", "2026-12-02 19:00:00"])   # order 7 was changed the next day
    buf = io.StringIO(); csv.writer(buf, lineterminator="\n").writerows(rows)
    return buf.getvalue()


def events_jsonl(s):
    sh = shop(s); r = random.Random(800 + sh["set"]); out = []
    for i in range(60):
        e = {"ts": f"2026-12-01 {9 + i % 10:02d}:{(i * 7) % 60:02d}:00", "type": ["view", "add_to_cart", "buy"][r.randint(0, 2)], "product": f"P{r.randint(1, 24):03d}"}
        if i >= 40:
            e["device"] = ["phone", "laptop"][r.randint(0, 1)]           # schema drift: a new field appears
        if i == 50:
            e = {"ts": e["ts"], "kind": "view", "product": e["product"]}  # and one row uses an old field name
        out.append(json.dumps(e))
    return "\n".join(out) + "\n"


def write(s, folder="raw", batch=1):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, f"orders_{batch}.csv"), "w", encoding="utf-8") as f:
        f.write(orders_csv(s, batch))
    if batch == 1:
        with open(os.path.join(folder, "products.json"), "w", encoding="utf-8") as f:
            json.dump(products(s), f, indent=1)
        with open(os.path.join(folder, "events.jsonl"), "w", encoding="utf-8") as f:
            f.write(events_jsonl(s))
    return folder
