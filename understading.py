import time
import random

container = []
for i in range(0, 5):
	n = random.randint(1, 20)
	container.append(n)
print(container)

#while return of __io(container) is false --> __s(container)#
#
def b(container):
	while not __io(container):
		__s(container)

#If no container, or sorted container = true, else = false#
#checks if first object is bigger than any following --> returns false#
def __io(container):
	if not container:
		return True
	last = container[0]
	for current in container[1:]:
		if last > current:
			return False
		#probably == #
		last = current
	return True

#randomly swaps i with new_pos#
def __s(container):
	z = 0
	for i in range(0, len(container)):
		new_pos = random.randint(0, len(container) -1)
		if i != new_pos:
			#addition/subtractions swap#
			"""example:
					x = 50
					y = 10

					x = x + y	x = 50 + 10
					y = x - y	y = 60 - 10
					x = x - y	x = 60 - 50
			"""
			container[i] += container[new_pos]
			container[new_pos] = container[i] - container[new_pos]
			container[i] -= container[new_pos]
			print(container, z)
			z += 1

# __s(container)
# print(__io(container))
a = time.time()
b(container)
b = time.time()

print(container, b-a)