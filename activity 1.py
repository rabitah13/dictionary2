# Given test dictionary
test_dict = {
    'a': 10,
    'b': 20,
    'c': 10,
    'd': 30,
    'e': 10
}

# Value whose frequency is to be checked
value = int(input("Enter the value to check frequency: "))

# Count frequency
frequency = list(test_dict.values()).count(value)

# Display result
print("Frequency of", value, "is:", frequency)