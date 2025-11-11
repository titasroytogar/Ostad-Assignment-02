# Take a list as input 
# I use input() and split() to get numbers from the user.

number = list(map(int, input("Enter the numbers for list (comma sparate) :").split(',')))

# Remove Duplicates
# Her, I use set() to remove duplicates, then convert it back to a list.

Unique_number= list(set(number))

# Count unique numbers
# use len() to find out the total value.

count= len(Unique_number)

# Return Dictonary 
# Make a dictonary like,

result ={"original": number, "Unique_Num": Unique_number, "count":count}


print("The value of dictonary is ", result )