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

    print("This is incomplete currently, not passing by!")


if __name__ == "__main__": sys.exit(main())