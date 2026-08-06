class NumberStats:
    def __init__(self):
        self.sum = 0
        self.numbers = 0

    def add_number(self, number:int):
        self.sum += number
        self.numbers += 1

    def count_numbers(self):
        return self.numbers

    def get_sum(self):
        return self.sum

    def average(self):
        return (self.sum / self.numbers) if self.numbers > 0 else 0

print("Please type in integer numbers:")
stats = NumberStats()
stats_even = NumberStats()
stats_odd = NumberStats()
loop_num = 0
while True:
    loop_num = int(input(""))
    if loop_num == -1:
        break
    else:
        stats.add_number(loop_num)
        if loop_num % 2 == 0:
            stats_even.add_number(loop_num)
        else:
            stats_odd.add_number(loop_num)

print(f"Sum of numbers: {stats.get_sum()}")
print(f"Mean of numbers: {stats.average()}")
print(f"Sum of even numbers: {stats_even.get_sum()}")
print(f"Sum of odd numbers: {stats_odd.get_sum()}")
