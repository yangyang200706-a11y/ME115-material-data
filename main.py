from pathlib import Path
INPUT_DIR = Path(__file__).resolve().parent


def parse_max_load(file_path):
	max_load=0.0
	
    # Read the log file and extract the data
	with file_path.open("r", encoding="utf-8") as handle:
		for line in handle:
			data_values = line.strip()
			parts = data_values.split()
			
            #Skips the First 6 lines
			if len(parts) != 4:
				continue
			if parts[0].lower() == "reading":
				continue
            
            #Get the Load Value
			load_value = float(parts[1])

			if max_load == 0.0 or load_value > max_load:
				max_load = load_value

	if max_load == 0.0:
		raise ValueError("No load values found in file.")
	return max_load

# - ENTER MATERIAL NAME - 
material = "steel"
file_path = INPUT_DIR / f"{material}.log"


max_load = parse_max_load(file_path)
print(f"Max load of {material}: {max_load}N")

