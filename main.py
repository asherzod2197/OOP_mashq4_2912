class Kalkulyator:
    def qoshish(self, a, b):
        return a + b

    def ayirish(self, a, b):
        return a - b

    def kopaytirish(self, a, b):
        return a * b

    def bolish(self, a, b):
        if b == 0:
            return "0 ga bo‘lish mumkin emas"
        return a / b


calc = Kalkulyator()

print("Qo‘shish:", calc.qoshish(10, 5))
print("Ayirish:", calc.ayirish(10, 5))
print("Ko‘paytirish:", calc.kopaytirish(10, 5))
print("Bo‘lish:", calc.bolish(10, 5))
print("Bo‘lish (xato):", calc.bolish(10, 0))
