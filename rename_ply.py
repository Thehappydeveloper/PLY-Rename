import os
import re
import argparse
from tqdm import tqdm


def parse_args():
    parser = argparse.ArgumentParser(description="Rename PLY files with a new prefix and sequential index.")
    parser.add_argument("folder", type=str, help="Path to the folder containing PLY files.")
    parser.add_argument("--prefix", type=str, required=True, help="New prefix for renamed files.")
    return parser.parse_args()


def get_ply_files(folder):
    return [f for f in os.listdir(folder) if f.lower().endswith('.ply')]


def extract_index(filename):
    match = re.search(r"_(\d+)(?:\.ply)?$", filename)
    if match:
        return int(match.group(1))
    return None


def main():
    args = parse_args()
    folder = args.folder
    prefix = args.prefix
    ply_files = get_ply_files(folder)
    if not ply_files:
        print("No .ply files found in the folder.")
        return

    # Sort files by index for consistent renaming
    indexed_files = []
    for f in ply_files:
        idx = extract_index(f)
        if idx is not None:
            indexed_files.append((idx, f))
    indexed_files.sort()

    if not indexed_files:
        print("No files with an index found.")
        return

    # Preview first rename
    first_old = indexed_files[0][1]
    first_new = f"{prefix}_1.ply"
    print(f"First file to rename: {first_old} -> {first_new}")
    cont = input("Continue and rename all files automatically? (y/n): ").strip().lower()
    if cont != 'y':
        print("Aborted.")
        return

    for new_idx, (orig_idx, fname) in enumerate(indexed_files, start=1):
        src = os.path.join(folder, fname)
        dst = os.path.join(folder, f"{prefix}_{new_idx}.ply")
        os.rename(src, dst)
        tqdm.write(f"Renamed: {fname} -> {prefix}_{new_idx}.ply")
    print("Renaming complete.")

if __name__ == "__main__":
    main()
