def pirate_ship():
    n, m = map(int, input().split())
    items = []

    for _ in range(m):
        name, weight, value = input().split()
        weight = int(weight)
        value = int(value)
        items.append({
            'name': name,
            'weight': weight,
            'value': value,
            'ratio': value / weight if weight > 0 else 0
        })

    items.sort(key=lambda x: x['ratio'], reverse=True)

    result = []
    remaining_capacity = n

    for item in items:
        if remaining_capacity <= 0:
            break

        if item['weight'] <= remaining_capacity:
            result.append({
                'name': item['name'],
                'weight': item['weight'],
                'value': item['value']
            })
            remaining_capacity -= item['weight']
        else:
            fraction = remaining_capacity / item['weight']
            result.append({
                'name': item['name'],
                'weight': round(remaining_capacity, 2),
                'value': round(item['value'] * fraction, 2)
            })
            remaining_capacity = 0

    result.sort(key=lambda x: x['value'], reverse=True)

    for item in result:
        print(f"{item['name']} {item['weight']:.2f} {item['value']:.2f}")


pirate_ship()