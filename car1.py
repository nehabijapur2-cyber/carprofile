import sys

# Check if 4 arguments are provided: brand, model, year, color
if len(sys.argv) == 5:
    brand = sys.argv[1]
    model = sys.argv[2]
    year = sys.argv[3]
    color = sys.argv[4]
else:
    # Default values
    brand = "SWIFT"
    model = "650"
    year = "2019"
    color = "grey"

print("car brand:", brand)
print("car model:", model)
print("car year:", year)
print("car color:", color)
