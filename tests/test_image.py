
from pathlib import Path
import shutil


source_path = "C:\\Users\\bhavi\\Downloads\\Coding Payground\\chat gpt - modified\\chatgpt-proxy-server\\generated-images\\2026-12-07T15-23-05-277Z_map_of_world_and_india_highlighted.png"

src_path = "2026-12-07T15-23-05-277Z_map_of_world_and_india_highlighted.png"
# C:\Users\bhavi\Downloads\Coding Payground\chat gpt - modified\chatgpt-proxy-server\generated-images
# 

from bhavai.helper.current_working_directory import current_working_directory_path
current_working_directory_path_ = current_working_directory_path['CWD']

cwd = Path(current_working_directory_path_)
bhavai_dir = cwd / ".bhavai"
# bhavai_dir = current_working_directory_path_ / ".bhavai"
bhavai_dir.mkdir(parents=True, exist_ok=True)

generated_dir = bhavai_dir / "generated"
generated_dir.mkdir(parents=True, exist_ok=True)
source_path_path = Path(source_path)
print(source_path_path)

print("source path : ", source_path)

# destination = generated_dir 
destination = generated_dir / src_path


print(destination)

shutil.copy2(source_path, destination)