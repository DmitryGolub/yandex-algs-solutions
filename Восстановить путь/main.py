from typing import List, Dict

def order_tickets(tickets: List[Dict[str, str]]) -> List[Dict[str, str]]:
    if not tickets:
        return []
    
    # Строим индекс и находим все города назначения
    by_from = {t["from"]: t for t in tickets}
    to_cities = {t["to"] for t in tickets}
    
    # Стартовый город - тот, что не является пунктом назначения
    start = next(city for city in by_from if city not in to_cities)
    
    # Восстанавливаем маршрут
    result = []
    cur = start
    while cur in by_from:
        result.append(by_from[cur])
        cur = by_from[cur]["to"]
    
    return result


# пример
tickets = [
    {"from": "London", "to": "Moscow"},
    {"from": "NY", "to": "London"},
    {"from": "Moscow", "to": "SPb"},
]
print(order_tickets(tickets))
# -> [{'from': 'NY', 'to': 'London'}, {'from': 'London', 'to': 'Moscow'}, {'from': 'Moscow', 'to': 'SPb'}]