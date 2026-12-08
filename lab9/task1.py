import math


def analyze(levels, threshold):
    low = levels[0] # стандрат мин
    high = levels[0] # стандрат макс
    total_q = 0.0 # summ energy

    count = 0 # count громких секунд
    first = None # номер первой громкой секунды (пока не найдена — None)
    last = None # номер последней громкой секунды (пока не найдена — None)

    cur_len = 0  # длина текущей непрерывной громкой серии (в секундах)
    cur_start = 0  # индекс секунды, с которой началась текущая серия
    cur_q = 0.0  # сумма энергии q для текущей серии

    best_len = 0 # рекордная длина самого длинного фрагмента
    best_start = None
    best_end = None
    best_q = 0.0

    for i in range(len(levels)):
        x = levels[i] # уровень звука в текущую i сек

        # Минимум и максимум
        if x < low:
            low = x
        if x > high:
            high = x

        # Энергия текущей секунды
        q = 10 ** (x / 10) # переводим децибелы
        # в относительный квадрат давления q
        total_q += q # + energy этой секунды к общей energy

        # Проверка порога громкости
        if x >= threshold: #сек громкая
            count += 1
            if first is None: # сек первая
                first = i # ее индекс
            last = i # индекс прследней

            if cur_len == 0: # начало громкого фрагмента
                cur_start = i
            cur_len += 1
            cur_q += q # + энергию текущей
            # секунды в копилку текущей серии

            if cur_len > best_len:
                best_len = cur_len # обновляем рекордную длину
                best_start = cur_start #начало запом
                best_end = i # конец
                best_q = cur_q # энергия
        else:
            cur_len = 0
            cur_q = 0.0

    total_leq = 10 * math.log10(total_q / len(levels))#вычисляем эквивалентный
    # уровень всей записи по формуле

    if count == 0:# нет громкого
        best_leq = None
    else:
        best_leq = 10 * math.log10(best_q / best_len)# то же самое, что
        #и другое ток лучшего фрагмента

    return low, high, total_leq, count, first, last, best_start, best_end, best_leq


def main():
    line1 = input().strip()
    line2 = input().strip()

    if not line2:
        print("Нет записи")
        return

    threshold = float(line1)
    levels = [float(x) for x in line2.split()]

    low, high, total_leq, count, first, last, best_start, best_end, best_leq = analyze(levels, threshold)

    print(f"Уровень: от {low:.1f} до {high:.1f} дБ")
    print(f"Эквивалентный уровень записи: {total_leq:.1f} дБ")
    print(f"Громких секунд: {count}")

    if count == 0:
        print("Первая громкая секунда: нет")
        print("Последняя громкая секунда: нет")
        print("Самый длинный фрагмент: нет")
        print("Эквивалентный уровень фрагмента: нет")
    else:
        print(f"Первая громкая секунда: {first}") #index start
        print(f"Последняя громкая секунда: {last}") # index end
        print(f"Самый длинный фрагмент: {best_start}-{best_end}")
        print(f"Эквивалентный уровень фрагмента: {best_leq:.1f} дБ")


if __name__ == "__main__":
    main()
