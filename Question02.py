# Take a set as input 
# I use input() and split() to get numbers from the user.

set1 = set(map(int, input("Enter the numbers for set (comma sparate) :").split(',')))
set2 = set(map(int, input("Enter the numbers for set (comma sparate) :").split(',')))  

#  Define a function
def set_operations (set1=set(), set2=set()):
    # For union 
    union_set= set1.union(set2)

    # For Intersection
    intersection_set= set1.intersection(set2)

    # Difference: Elements in set1 but not in set2
    difference_set= set1.difference(set2)

    #Return all three results
            #You can return them as a dictionary or as multiple values
    
    return {"union": union_set, "intersection": intersection_set, "difference": difference_set}

# Call the funtion 
result = set_operations(set1, set2)

# Show output 
print("Here result is (set1 to set2): ",result)