from pathlib import Path
import shutil

cat_picture = Path(__file__).with_name("cat.jpg")
cat_output = Path("/output/entry.png")
cat_output.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(str(cat_picture), str(cat_output))
