message = input("Enter any message:")
reversed = ""
for char in message:
    reversed = char + reversed
print(f"The reversed message is: {reversed}")