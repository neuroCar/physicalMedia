import subprocess, os
from pathlib import Path
from ruamel.yaml import YAML

USER = os.environ["USER"]
dir = f"/run/media/{USER}/{next(os.scandir(f"/run/media/{USER}")).name}"

yaml = YAML()
yamlF = yaml.load(Path(f"{dir}/test.yaml"))

match yamlF['program']['name']:
    case "Video":
        path = yamlF['program']['path']
        subprocess.run(["mpv", dir+path], check=True)
    case "Steam Game":
        subprocess.run(["steam", f"steam://run/{yamlF['program']['id']}"])