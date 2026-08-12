services ={
    "General cleaning": 150000,
    "Deep cleaning": 380000,
    "Carpet cleaning": 120000,
    "Fumigation cleaning": 250000
}
#print(services)
#print(services["Deep cleaning"])
services["office cleaning"]= 500000
#print(services)
services["Carpet cleaning"] = 140000
#print(services)
del(services["Fumigation cleaning"])
#print(services)
#print("Carpet cleaning" in services)

#AURA CLEANING SOLUTION -Service _Price_Lookup
aura_prices = {
    "general cleaning": 250000,
    "deep cleaning": 380000,
    "carpet cleaning": 120000
}
print("Welcome to Aura Cleaning Solutions")
print("Available Services")

#loop through the dictionary to display a numbered menu
for i, service in enumerate(aura_prices, start=1):
    print(f"{i}. {service.title()}")
    
    # Ask the user what they want
choice= input("\nEnter a Service name: ").lower()

# Check if it exists, and respond accordingly
if choice in aura_prices:
    print(f"The price is UGX {aura_prices[choice]}")
else:
    print("Sorry that Service is not available")