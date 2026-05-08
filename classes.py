class Plant():

	number_of_plants = 0

	def __init__(self, species, height, place):
		self.species = species
		self. height = height
		self.place = place
		Plant.number_of_plants += 1
	
	def introduce(self):
		if self.height == 'smoll':
			return("Hi, my name is {} and I am {}. I live in the {}.".format(self.species,self.height,self.place))
		if self.height > 0:
			size = 'high'
		elif self.height < 0:
			size = 'low'
		return("Hi, my name is {} and I am {}cm {}. I live in the {}.".format(self.species,self.height,size,self.place))

class MiniPlants(Plant):
	def __init__(self, species, smoll, place):
		self.smoll = smoll
		super().__init__(species, smoll, place)


Efeu = Plant('Efeu', -30, 'Büro')
Bonsai = Plant('Bonsai', 30, 'Livingroom')
Rose = Plant('Rose', 25, 'Livingroom')
MiniBonsai = MiniPlants('MiniBonsai', 'smoll', 'Büro')


Efeu.introduce()
Bonsai.introduce()

print(MiniBonsai.introduce())

print(Plant.number_of_plants)


# f = open('plants.txt', 'a')
# f.write('')
# f.write(Efeu.introduce())
# f.write('')
# f.write(Rose.introduce())
# f.close()

# f = open('plants.txt', 'r')
# print(f.read())