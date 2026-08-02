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
print("Carpet cleaning" in services)
