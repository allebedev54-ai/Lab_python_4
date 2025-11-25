ROWS = 2          
COLS = 4          
CAPACITY = ROWS * COLS   
START_SCORE = 20         
ANTIDOTE_CODE = "d"      

# Описание всех предметов из таблицы
ITEMS = [
    {"name": "rifle",     "code": "r", "size": 3, "value": 25},
    {"name": "pistol",    "code": "p", "size": 2, "value": 15},
    {"name": "ammo",      "code": "a", "size": 2, "value": 15},
    {"name": "medkit",    "code": "m", "size": 2, "value": 20},
    {"name": "inhaler",   "code": "i", "size": 1, "value": 5},
    {"name": "knife",     "code": "k", "size": 1, "value": 15},
    {"name": "axe",       "code": "x", "size": 3, "value": 20},
    {"name": "talisman",  "code": "t", "size": 1, "value": 25},
    {"name": "flask",     "code": "f", "size": 1, "value": 15},
    {"name": "antidote",  "code": "d", "size": 1, "value": 10},
    {"name": "supplies",  "code": "s", "size": 2, "value": 20},
    {"name": "crossbow",  "code": "c", "size": 2, "value": 20},
]


def choose_items():
    items = ITEMS.copy()       
    chosen_codes = []          
    # находим словарь с антидотом
    antidote_item = next(item for item in items if item["code"] == ANTIDOTE_CODE)
    chosen_codes.append(ANTIDOTE_CODE) 

    free_capacity = CAPACITY - antidote_item["size"]  

    # убираем антидот из списка items, чтобы не выбрать его второй раз
    items = [item for item in items if item["code"] != ANTIDOTE_CODE]

    n = len(items) 
    dp = [[0] * (free_capacity + 1) for _ in range(n + 1)]

    # take[i][w] — брали ли мы i-й предмет в оптимальном решении для (i, w)
    take = [[False] * (free_capacity + 1) for _ in range(n + 1)]

    # заполняем таблицу dp
    for i in range(1, n + 1):
        item = items[i - 1]
        size = item["size"]
        value = item["value"]

        for w in range(0, free_capacity + 1):
            # вариант 1: не брать этот предмет
            best = dp[i - 1][w]

            # вариант 2: взять предмет, если он помещается
            if size <= w:
                candidate = dp[i - 1][w - size] + value
                if candidate > best:
                    best = candidate
                    take[i][w] = True  
            dp[i][w] = best

    #Восстанавливаем, какие предметы взяли

    w = free_capacity
    for i in range(n, 0, -1):
        if take[i][w]:
            item = items[i - 1]
            chosen_codes.append(item["code"])
            w -= item["size"]

    #Считаем итоговые очки по правилу из задания
    code_to_item = {item["code"]: item for item in ITEMS}
    total_score = START_SCORE

    for code, item in code_to_item.items():
        if code in chosen_codes:
            total_score += item["value"]   
        else:
            total_score -= item["value"]  

    cells = []
    for code in chosen_codes:
        size = code_to_item[code]["size"]
        cells.extend([code] * size)  
    if len(cells) < CAPACITY:
        cells.extend(["."] * (CAPACITY - len(cells)))
    inventory = []
    for row_index in range(ROWS):
        start = row_index * COLS
        end = start + COLS
        row = cells[start:end]
        inventory.append(row)

    return chosen_codes, total_score, inventory


if __name__ == "__main__":
    chosen, score, inventory = choose_items()
    print("Выбранные предметы (коды):", chosen)
    print("Итоговые очки выживания:", score)
    print("Инвентарь:")
    for row in inventory:
        print(" ".join(f"[{cell}]" for cell in row))