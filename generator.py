def my_range(first : int, last : int, step : int):
    i = first
    while i <= last:
        yield i
        i += step

for i in my_range(1, 10, 2):
    print(i)

g = my_range(1, 10, 2)
print(list(g))



class My_Range:
    def __init__(self, first : int, last : int, step : int):
        self.first = first
        self.last = last
        self.step = step
        self.i = first

    def __iter__(self):
        return self

    def __next__(self):
        if self.i <= self.last:
            current = self.i
            self.i += self.step
            return current
        raise StopIteration

for i in My_Range(1, 10, 2):
    print(i)

g = My_Range(1, 10, 2)
print(list(g))