def untransformed():
	for i in range(0, 10, 2):
		for j in range(0, i):
			print(i, " + ", j ," = ", j+i)

def transformed():
	i = 0
	while i < 10:
		j = 0
		while j < i:
			print(i ," + " ,j , " = " ,i+j)
			j += 1
		i += 2

untransformed()
print("")
transformed()