ves, rost = map(float, input("Введите вес (кг) и рост (м) через пробел: ").split())

imt = ves / (rost * rost)

print(f"Ваш индекс массы тела: {imt:.1f}")