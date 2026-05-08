##Generator##
def prim():
	n = 2
	while True:
		for x in range(2, n):
			if n % x == 0:
				break
		else:
#yield = returns from func without destroying the state of local var#
			yield n
		n += 1

j = 0
for n in prim():
	print(n)
	j += 1
	if j > 100:
		break