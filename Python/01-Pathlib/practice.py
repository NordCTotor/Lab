from pathlib import Path
from zipfile import ZipFile

def main_practice():
    base_path = Path.cwd()
    #checking if the base_path exists
    if not base_path.exists() or not base_path.is_dir():
        print(f"The path {base_path} does not exist or is not a directory.")
        return
    print(f"Base path is set to: {base_path}")
    # checking if .zip files exist in the base_path
    zip_files = list(base_path.rglob("*.zip"))
    if not zip_files:
        print(f"No .zip files found in {base_path} or its subdirectories.")
        return
    print(f"Found {len(zip_files)} .zip files in {base_path} and its subdirectories.")
    for path in base_path.rglob("*.zip"):
        with ZipFile(path, 'r') as zip_ref:
            extract_path = path.parent 
            print(extract_path)
            zip_ref.extractall(extract_path)
            print(f"Extracted {path} to {base_path}")
    # for each extracted directory, look for conf directory and process .template files
        for path in base_path.rglob("*"):
            if not path.is_dir():
                continue # Skip if not a directory
            extract_path = path # Assuming extraction is done in the same directory as the zip file     
            
            conf_dir = extract_path / "conf"
            print(f"Looking for conf directory at {conf_dir}")
            if conf_dir.exists() and conf_dir.is_dir():
                # verify if .template files exist
                template_files = list(conf_dir.rglob("*.template"))
                if not template_files:
                    print(f"No .template files found in {conf_dir}.")
                    continue
                print(f"Found {len(template_files)} .template files in {conf_dir}.")
                for template_file in template_files:
                    new_file = template_file.with_suffix('')
                    new_file.write_text(template_file.read_text())
                    print(f"Created {new_file} from {template_file}")
