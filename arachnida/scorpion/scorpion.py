import argparse
from PIL import Image
from PIL.ExifTags import TAGS
import os
from pprint import pprint
import datetime

def parse_args(args):
    allowed = {"jpg", "jpeg", "png", "gif", "bmp"}
    results = []

    for path in args.image:
        if path.split('.')[-1].lower() not in allowed:
            return -1
        else:
            img = Image.open(path)
            width, height = img.size
            size_bytes = os.path.getsize(path)
            creation_timestamp = os.path.getctime(path)
            creation_date = datetime.fromtimestamp(creation_timestamp).strftime("%Y-%m-%d %H:%M:%S")
            fmt = img.format

            exif = img.getexif()
            output_exif = {}
            if exif:
                 for tag_id, value in exif.items():
                      tag = TAGS.get(tag_id, tag_id)
                      output_exif[tag] = value 
            info = {
                 "path": path,
                 "format": fmt,
                 "file_size": size_bytes,
                 "creation date": creation_date,
                 "width": width,
                 "height": height,
                 "exif": output_exif
            }
            results.append(info)
    return results

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'image',
        type=str,
	nargs='+',
    )
    args = parser.parse_args()
    results = parse_args(args)
    if results == -1:
        print("Unsupprted file extension")
        return
    for r in results:
         pprint(r)
	
if __name__ == "__main__":
	main()
