#!/bin/env python3

import os,sys,json

def main():
    # check if it's in this directory or the previous
    if not os.path.exists("scripts/mkindex.py") or os.path.exists("mkindex.py"):
        print("You don't seem to be in the correct directory, either be in the same directory as the script itself, or the same directory as index.md also known as the previous directory from mkindex.py")
        return 1
    try:
        if os.path.exists("scripts/index.json"):
            with open("scripts/index.json", encoding="utf-8") as f:
                json_config = json.load(f)
        elif os.path.exists("index.json"):
            with open("index.json", encoding="utf-8") as f:
                json_config = json.load(f)
        else:
            print("Config doesn't seem to exist, either you aren't in the correct directory, which you probably are, or something else has occurred")
            return 1
    except Exception as e:
        print("An exception seems to have occurred: "+str(e))
        return 1

    header_text = "\n".join(json_config["header"]).splitlines()
    brid_list = json_config["brids"]
    header_lines=[]
    header_lines.extend(header_text)
    header_lines.append(json_config["css"])
    header_lines.append("")
    brids = []
    for brid in brid_list:
        # brid: name
        # img: image location
        # md: markdown doc
        line = f"### ![{brid["brid"]} image preview]({brid["img"]}) [{brid["brid"]}]({brid["md"]}.md)"
        brids.append(line)
    brids.sort()
    header_lines.extend(brids)
    file_output = "\n".join(header_lines)
    with open("index.md","w") as f: f.write(file_output)
    return 0


if __name__ == "__main__": sys.exit(main())

