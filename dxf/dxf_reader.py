from collections import Counter

def read_dxf_file(file_path):
    print()
    print("Opening File")
    print(file_path)
    with open(
            file_path,
            "r",
            errors="ignore"
    ) as f:
        lines = f.readlines()
    print(
        f"Total Lines : {len(lines)}"
    )
    return len(lines)

def entity_summary(file_path):
    counts = {
        "INSERT": 0,
        "TEXT": 0,
        "MTEXT": 0,
        "LWPOLYLINE": 0
    }
    with open(
            file_path,
            "r",
            errors="ignore"
    ) as f:
        lines = f.readlines()
    for i in range(len(lines) - 1):
        code = lines[i].strip()
        value = lines[i + 1].strip()
        if code == "0":
            if value in counts:
                counts[value] += 1
    return counts

def extract_insert_names(file_path):
    inserts = []
    with open(
            file_path,
            "r",
            errors="ignore"
    ) as f:
        lines = f.readlines()
    for i in range(len(lines)-3):
        if (
            lines[i].strip() == "0"
            and
            lines[i+1].strip() == "INSERT"
        ):
            for j in range(i, min(i+100, len(lines)-1)):
                if lines[j].strip() == "2":
                    inserts.append(
                        lines[j+1].strip()
                    )
                    break
    return inserts

def count_blocks(file_path):
    blocks = extract_insert_names(
        file_path
    )
    filtered = []
    for block in blocks:
        if clean_block_name(block):
            filtered.append(block)
    return Counter(filtered)

def clean_block_name(block_name):
    name = block_name.upper()
    if "|" in name:
        return False
    if name.startswith("*"):
        return False
    if "$" in name:
        return False
    if "TITLE" in name:
        return False
    if "DIM" in name:
        return False
    if "LOGO" in name:
        return False
    if "_" in name:
        return False
    if len(name)<=3:
        return False
    return True