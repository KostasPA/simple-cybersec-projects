import hashlib 
import os 

filepath = input("Give me the file path:")


if(os.path.exists(filepath)):
    try:
        with open(filepath, "rb") as f:
            current_hash = hashlib.sha256(f.read()).hexdigest()
        
        hash_filename = filepath.replace("/","_").replace(".","_") + ".hash"
        os.makedirs("hashes", exist_ok=True)

        hash_filepath = os.path.join("hashes", hash_filename)

        if not os.path.exists(hash_filepath):
            with open(hash_filepath, "w") as f:
                    f.write(current_hash)
            print("Baseline saved!")
        else:
            with open(hash_filepath, "r") as f:
                    saved_hash = f.read()
            if saved_hash == current_hash:
                    print("File is unchanged")
            else:
                    print("WARNING: File has been modified!")
    except PermissionError:
            print("Δεν εχεις δικαίωμα πρόσβασης σε αυτό το αρχείο")
    except Exception as ela:
            print("An error occured: ", ela)
else:
    print("You must have something wrong")

