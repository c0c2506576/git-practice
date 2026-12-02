def main():
    items = [
        {"name": "コーヒー", "amount": 300, "num": 2},
        {"name": "本", "amount": 500, "num": 1},
    ]
    items = add_item(items)
    print_items(items)

def add_item(items):
    items.append({"name": "クッキー", "amount": 100, "num": 3})
    return items

def print_items(items):
    print("|商品名|金額|商品数|")
    print("|----|----|----|")
    for item in items:
        print(f"|{item['name']}|{item['amount']}|{item['num']}|")

if __name__ == "__main__":
    main()