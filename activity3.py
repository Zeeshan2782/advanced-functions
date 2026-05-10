'''square={
   "1":1,
   "2":4,
     "3":9,
    "4":16,
    "5":25,
}
print(square)'''
square={str(x):x**2 for x in [1,2,3,4,5]}
print(square)