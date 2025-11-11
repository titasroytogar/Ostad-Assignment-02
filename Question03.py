# Create a tuple with (mixed data type)
# Let this tuple is (int, string, float)
Tuple= (19,"Titas",4.96 )

# Unpack the tuple
age, name, GPA= Tuple


# Create another tuple with similar types to compare

Tuple01=(18, "Taposh", 5.00)

# Compare the tuple

compare_tuple01= (Tuple==Tuple01)
compare_tuple02=(Tuple != Tuple01)
compare_tuple03=(Tuple > Tuple01)
compare_tuple04=(Tuple < Tuple01)

# Show the output with logical statement(True % False )

print(compare_tuple01)
print(compare_tuple02)
print(compare_tuple03)
print(compare_tuple04)


# Comment on difference between list and tuple


#  Tuples are immutable (cannot be changed after creation).
#Lists are mutable (can be changed — elements added, removed, or modified).