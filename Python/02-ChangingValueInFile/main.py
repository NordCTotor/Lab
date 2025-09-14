from pathlib import Path
from yaml import safe_load, safe_dump

def main():
    print("Hello from 02-changingvalueinfile!")
    
    conf_path = Path.cwd()/"conf.yaml"
    print(f"Looking for config.yaml at: {conf_path}")
    if not conf_path.exists():
        print("config.yaml does not exist. Creating a default one.")
    
    with conf_path.open("r") as f:
        dic_conf = safe_load(f) or {}
    print(f"Current configuration: {dic_conf}")


    file_path = Path(Path.cwd()/"totot.tuu")

    with file_path.open('r', encoding='UTF-8') as content_file:
        content = content_file.readlines()
        print(f"Original file content:\n{content}")
        updated_content = []
        print(content)
        for line in content:
            if "PORT=<PORT NUMBER>" in line:
                line = line.replace("PORT=<PORT NUMBER>", f'PORT:{str(dic_conf["PORT"])}')
            updated_content.append(line)
            print(updated_content)
        updated_content_str = ''.join(updated_content)
        print(updated_content_str, file=open(file_path, 'w', encoding='UTF-8'))

if __name__ == "__main__":
    main()
