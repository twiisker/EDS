from sorts import sort
import random

# list of sorted numbers, low=0, high=len(list), x=searched number#
def binarySearch(nums, low, high, x):
	#Checks if high is bigger or at least equal to low#
	if high >= low:
		#calc of middle
		mid = (high + low) // 2
		#if mid == x return
		if nums[mid] == x:
			return mid
		#if x is smaller than mid, check from low to mid-1#
		elif x < nums[mid]:
			return binarySearch(nums, low, mid-1, x)
		#if x larger than mid, check from mid+1 to high
		else:
			return binarySearch(nums, mid+1, high, x)
	#if high is smaller than low, than number is not in list#
	else:
		return -1

searchedNum = random.randint(0, 1000)
print("The searched Number is:",searchedNum)
for i in sort():
	print(i)
	print(binarySearch(i, 0, len(i), searchedNum))