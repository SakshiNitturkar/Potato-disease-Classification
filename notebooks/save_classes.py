
# run this after creating train generator to save class indices mapping
import json, os
mapping = {"0":"healthy","1":"early_blight","2":"late_blight"}
os.makedirs(os.path.join(os.getcwd(), "..", "data"), exist_ok=True)
with open(os.path.join(os.getcwd(), "..", "data", "classes.json"), 'w') as f:
    json.dump(mapping, f)
print("Saved classes.json")
