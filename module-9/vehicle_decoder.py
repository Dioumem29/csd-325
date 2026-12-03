# Vehicle Decoder
import requests
import json
# Decode VIN (Vehicle Identification Number) using NHTSA API
vin = input("Enter the vehicle VIN: ")

url = f"https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVinValues/{vin}?format=json"

response = requests.get(url, timeout=30)

print("Connection status:", response.status_code)
print("\nUnformatted vehicle data:")
print(response.text)

# Convert the API response into Python data
data = response.json()

# Display the formatted vehicle data
print("\nFormatted vehicle data:")
print(json.dumps(data, indent=4))

# Extract vehicle information
vehicle = data["Results"][0]

# Display a vehicle summary
print("\n===== VEHICLE INFORMATION =====")

print("Make:", vehicle["Make"])
print("Model:", vehicle["Model"])
print("Year:", vehicle["ModelYear"])
print("Trim:", vehicle["Trim"])
print("Engine size:", vehicle["DisplacementL"], "L")
print("Cylinders:", vehicle["EngineCylinders"])
print("Horsepower:", vehicle["EngineHP"])
print("Fuel type:", vehicle["FuelTypePrimary"])
print("Transmission:", vehicle["TransmissionStyle"])
print("Drive type:", vehicle["DriveType"])

# Connect to the NHTSA safety recalls API
recall_url = "https://api.nhtsa.gov/recalls/recallsByVehicle"

parameters = {
    "make": vehicle["Make"],
    "model": vehicle["Model"],
    "modelYear": vehicle["ModelYear"]
}

try:
    recall_response = requests.get(
        recall_url, params=parameters, timeout=30
    )

    print("\n===== SAFETY RECALLS =====")
    print("Connection status:", recall_response.status_code)

    recall_response.raise_for_status()

    recall_data = recall_response.json()
    recalls = recall_data["results"]

    print("Total recall campaigns:", len(recalls))

    if not recalls:
        print("No recall campaigns found.")

    else:
        for recall in recalls:
            print("\nRecall number:", recall["NHTSACampaignNumber"])
            print("Date:", recall["ReportReceivedDate"])
            print("Component:", recall["Component"])
            print("Problem:", recall["Summary"])
            print("Risk:", recall["Consequence"])
            print("Solution:", recall["Remedy"])
            print("-" * 50)

except requests.exceptions.RequestException as error:
    print("Recall connection error:", error)