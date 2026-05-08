import time

def move(n, f, t):
	print("Move {} from {} to {}!".format(n, f, t))

#number of disc, from, helper, to#
def hanoi(n, f, h, t):
	if n==0:
		pass
	else:
		hanoi(n-1, f, t, h)
		move(n, f, t)
		hanoi(n-1, h, f, t)

l = []
for i in range(20):
	s = time.time()
	hanoi(8, "A", "B", "C")
	e = time.time()
	t = e - s
	l.append(t)

mt = 0
i = 1
for t in l:
	print("{} iteration took: {}".format(i, t))
	mt += t
	i += 1
print("the mean time is: ",mt/len(l), "seconds")