#Exchange EURO for Berner = 7€; Pfund = 5€; Kreuzer = 1€#

def exchange(euro, i):
	if euro == 0:
		return "No exchange needed"
	
## for 10 a) ##
	#amount of berner
	berner1 = euro // 7
	#subtracting berners for new calcs
	euro1 = euro - (berner1 * 7)
	#amount of pfund
	pfund1 = euro1 // 5
	#amount of kreuzer
	kreuzer1 = euro1 - (pfund1*5)
	#total amount of coins
	total1 = berner1 + pfund1 + kreuzer1
	coins = {"Berner" : berner1, "Pfund" : pfund1, "Kreuzer" : kreuzer1}
	
## for 10 b) ##
	pfund2 = euro // 5
	kreuzer2 = euro - (pfund2*5)
	total2 = pfund2 + kreuzer2
	
## for 10 a) ##
	if i == 'a':
		return coins
## for 10 b) ##
	else:
		if total1 == total2:
			return{"Berner":berner1,"Pfund":pfund1,"Kreuzer":kreuzer1},{"Berner":0,"Pfund":pfund2,"Kreuzer":kreuzer2}
		elif total1 < total2:
			return{"Berner" : berner1, "Pfund" : pfund1, "Kreuzer" : kreuzer1}
		else:
			return{"Berner" : 0, "Pfund" : pfund2, "Kreuzer" : kreuzer2}

#10 a) with i = 'a'
print(exchange(450, 'a'))

#10 b) with i != 'a'
print(exchange(15, 1))