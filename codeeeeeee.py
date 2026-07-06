
stories = [
    "The forest had many medicinal plants which are now disappearing",
    "Rivers earlier had clean water with many fish species",
    "Traditional farming protected soil and crops naturally",
    "Use of chemicals has reduced bird population",
    "Old people knew seasons by observing animal behavior"
]

categories = ["Plants", "Water", "Soil", "Animals", "Environment"]



def clean_text(text):
    text = text.lower()
    cleaned = ""
    for char in text:
        if char.isalpha() or char == " ":
            cleaned += char
    return cleaned

cleaned_stories = [clean_text(s) for s in stories]



keywords = ["plant", "water", "soil", "fish", "animal", "bird", "forest"]

print("IMPORTANT WORDS FOUND IN TRADITIONAL KNOWLEDGE:\n")

for story in cleaned_stories:
    for word in keywords:
        if word in story:
            print("Story:", story)
            print("-> Important Keyword:", word)
            print("-" * 50)



print("\nSIMULATION OF TEK LOSS OVER YEARS (ADVANCED MODEL)\n")

years = 10
tek_level = 100

# Defining ecological multipliers (for realistic modelling)
climate_factor = 0.8
species_factor = 0.6
soil_factor = 0.7

for year in range(1, years + 1):
    tek_level -= 5  # TEK declines yearly due to modernization & loss of traditions

    # Average ecological influence multipliers
    biodiversity = tek_level * (climate_factor + species_factor + soil_factor) / 3

    print("Year:", year)
    print("TEK Level:", tek_level, "%")
    print("Biodiversity Index:", round(biodiversity, 2))
    print("-" * 40)


print("\nFINAL AI REPORT")
print("===================================")
print("Total Stories Analyzed:", len(stories))
print("Observation: TEK contains important knowledge related to plants, animals, and water.")
print("Impact: Decline in TEK directly affects biodiversity levels in the ecosystem.")
print("Conclusion: Preserving and digitizing TEK is essential for future ecological balance.")
print("Recommendation: Encourage digital archives, field documentation, and AI text analysis.")
print("===================================")
print("PROJECT COMPLETED SUCCESSFULLY ✅")
