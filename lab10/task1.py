def selection_sort(hooks):
    """Сортировка выбором пар (метка, координата) по координате."""
    n = len(hooks)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            # Сравниваем именно координаты (индекс 1 в кортеже)
            if hooks[j][1] < hooks[min_idx][1]:
                min_idx = j
        hooks[i], hooks[min_idx] = hooks[min_idx], hooks[i]


def check_distance(hooks, k, d): #можно ли разместить k картин с шагом не меньше d
    chosen = [hooks[0]]          # Всегда берем самый левый крючок
    last_pos = hooks[0][1]       # Координата последнего занятого крючка

    for i in range(1, len(hooks)):
        if len(chosen) == k:     # Если уже набрали нужное число картин — стоп
            break
        if hooks[i][1] - last_pos >= d:
            chosen.append(hooks[i])
            last_pos = hooks[i][1]

    if len(chosen) == k:
        return chosen #возвращает список выбранных крючков
    return None


def find_max_distance(hooks, k):
    """Бинарным поиском находит наибольшее расстояние d и лучший план."""
    left = 0
    right = hooks[-1][1] - hooks[0][1]  # Максимально возможное расстояние
    best_d = 0
    best_plan = None

    while left <= right:
        mid = (left + right) // 2
        plan = check_distance(hooks, k, mid)

        if plan is not None:
            # Расстояние mid подходит! Запоминаем и пробуем взять еще больше
            best_d = mid
            best_plan = plan
            left = mid + 1
        else:
            # Слишком широко, картины не влезли -> уменьшаем расстояние
            right = mid - 1

    return best_d, best_plan


def main():
    n, k = map(int, input().split())
    hooks = []
    for _ in range(n):
        label, coord = input().split()
        hooks.append((label, int(coord)))

    # 1. Сортируем крючки слева направо
    selection_sort(hooks)

    # 2. Ищем максимальное расстояние бинарным поиском
    best_d, best_plan = find_max_distance(hooks, k)

    # 3. Выводим результат
    print(f"Расстояние: {best_d} см")
    for label, coord in best_plan:
        print(f"{label} {coord}")


if __name__ == "__main__":
    main()
