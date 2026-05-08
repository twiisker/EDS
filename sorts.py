import random
import time

def genNums():
   nums1 = []
   nums2 = []
   nums3 = []
   nums4 = []
   nums = [nums1, nums2, nums3, nums4]

   for i in range(100):
      n = random.randint(0, 1000)
      for num in nums:
         num.append(n)

   return nums1, nums2, nums3, nums4

##Bubblesort##
def bubbleSort(nums1):
   size = len(nums1)
   for i in range(len(nums1)):
      #print("bubbleSort",i, nums1)
      for j in range(0, size - i -1):
         if nums1[j] > nums1[j+1]:
            nums1[j], nums1[j+1] = nums1[j+1], nums1[j]
   return nums1

# sb = time.time()
# bubbleSort(nums1)
# eb = time.time()
# print("BubbleSort took:", eb - sb, "seconds")

print("")

##Insertionsort##
def insertionSort(nums2):
   for i in range(1, len(nums2)):
      #print("insert",i, nums2)
      key = nums2[i]
      j = i-1
      while j >=0 and key < nums2[j]:
             nums2[j+1] = nums2[j]
             j -= 1
      nums2[j+1] = key
   #print("insert",i+1, nums2)
   return nums2

# si = time.time()
# insertionSort(nums2)
# ei = time.time()
# print("InsertionSort took:", ei - si, "seconds")

print("")

##GnomeSort##

def gnomeSort(nums3):
   index = 0
   #i = 0
   n = len(nums3)
   while index < n:
      #print("gnome",i, nums3)
      #i += 1
      if index == 0:
         index += 1
      if nums3[index] >= nums3[index -1]:
         index += 1
      else:
         nums3[index], nums3[index-1] = nums3[index-1], nums3[index]
         index -= 1
   return nums3

# sg = time.time()
# gnomeSort(nums3)
# eg = time.time()
# print("GnomeSort took:", eg - sg, "seconds")

print("")

##SelectionSort##

def selectionSort(nums4):
   for i in range(len(nums4)):
      #print("selection", i, nums4)
      min_E = i
      for j in range(i+1, len(nums4)):
         if nums4[min_E] > nums4[j]:
            min_E = j

      nums4[i], nums4[min_E] = nums4[min_E], nums4[i]
   return nums4

# ss = time.time()
# selectionSort(nums4)
# es = time.time()
# print("SelectionSort took:", es - ss, "seconds")

def sort():
   nums1, nums2, nums3, nums4 = genNums()
   sorted1 = bubbleSort(nums1)
   sorted2 = insertionSort(nums2)
   sorted3 = gnomeSort(nums3)
   sorted4 = selectionSort(nums4)

   return sorted1, sorted2, sorted3, sorted4