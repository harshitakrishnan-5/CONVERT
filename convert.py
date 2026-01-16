import sys
def km_to_miles(km):
    return km * 0.621371
def miles_to_km(miles):
    return miles / 0.621371
if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python convert.py <value> <unit>")
        print("<unit> should be 'km' or 'miles' (in lower case)")
        sys.exit(1)
    distance = float(sys.argv[1])
    unit = sys.argv[2]
    if unit == "km":
        print(f"{distance} km = {km_to_miles(distance)} miles")
    elif unit == "miles":
        print(f"{distance} miles = {miles_to_km(distance)} km")
    else:
        print("Invalid unit. Please use 'km' or 'miles'.")