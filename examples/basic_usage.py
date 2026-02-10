from nullsec_payload_wificonfuser.core import SSIDGenerator
g=SSIDGenerator()
print("Random SSIDs:")
for s in g.generate_random(5): print(f"  {s}")
print("\nBusiness themed:")
for s in g.generate_themed("business",3): print(f"  {s}")
print("\nSimilar to HomeNetwork:")
for s in g.generate_similar("HomeNetwork",3): print(f"  {s}")
