# import random 
# import time
# import matplotlib.pyplot as plt

# def sort(arr):
#  if len(arr) <=1:
#   return(arr)
    
#  plot= arr[0]
#  left=[y for y in arr[1:] if y<=plot]
#  right=[y for y in arr[1:] if y>=plot]
#  return sort(left)+[plot]+sort(right)
# sizes=[300,600,900,12000,1500]
# time=[]
# for n in sizes:
#   arr= [random.randint(1,1000) for __ in range(n)]
#   print(arr)
#   start=time.time()
#   print(sort(arr))
#   end=time.time()
#   time.append(end-start)
#   print(time)

#   plt.plot(sizes,time,marker='o')
#   plt.title('sort:time vs number of elements')
#   plt.xlabel('number of elements')
#   plt.ylabel('time taken in seconds')
#   plt.grid(True)
#   plt.show()
 

# def find_subsets(S, target, current=[], index=0):
#     # Base case: if target is reached, print the subset
#     if sum(current) == target:
#         print(current)
#         return True

#     # If target exceeded or all elements checked, stop
#     if index >= len(S) or sum(current) > target:
#         return False

#     found = False
#     # Include current element
#     found |= find_subsets(S, target, current + [S[index]], index + 1)
#     # Exclude current element
#     found |= find_subsets(S, target, current, index + 1)

#     return found


# # Example usage
# S = [1, 2, 5, 6, 8]
# d = 9

# print(f"Subsets of {S} that sum to {d}:")
# if not find_subsets(S, d):
#     print("No subset found with the given sum.")


