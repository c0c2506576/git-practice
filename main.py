def main():
    items = [
        {"name": "コーヒー", "amount": 300, "num": 2},
        {"name": "本", "amount": 500, "num": 1},
    ]
    # ここに機能を追加
    print_items(items)

def print_items(items):
    print("|商品名|金額|商品数|")
    print("|----|----|----|")
    for item in items:
        print(f"|{item['name']}|{item['amount']}|{item['num']}|")

if __name__ == "__main__":
    main()