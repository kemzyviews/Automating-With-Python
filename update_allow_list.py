# Algorithm to update an allow list of IP addresses.
# It removes any IP address that appears on the remove list,
# so those users can no longer access restricted content.

# Name of the file that holds the allow list
import_file = "allow_list.txt"

# IP addresses that should no longer have access
remove_list = ["192.168.97.225", "192.168.158.170", "192.168.201.40", "192.168.58.57"]

# Open the allow list file in read mode ("r").
# The with statement closes the file automatically when the block ends.
with open(import_file, "r") as file:

    # Read the file's contents into one string
    ip_addresses = file.read()

# Split the string at whitespace so each IP address becomes a list item.
# A list is needed so individual addresses can be removed.
ip_addresses = ip_addresses.split()

# Loop through each IP address on the remove list
for element in remove_list:

    # Only remove the address if it is in the allow list.
    # This avoids an error, because .remove() fails on missing items.
    if element in ip_addresses:

        # Remove the address from the allow list
        # (safe here because the allow list has no duplicates)
        ip_addresses.remove(element)

# Convert the list back to a string, with each IP address on its own line
ip_addresses = "\n".join(ip_addresses)

# Open the file in write mode ("w") to replace its contents
with open(import_file, "w") as file:

    # Write the updated allow list to the file
    file.write(ip_addresses)

# Read the file again to confirm the update worked
with open(import_file, "r") as file:
    text = file.read()

# Display the updated allow list
print(text)
