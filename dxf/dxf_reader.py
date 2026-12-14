#ALL THE .DFX FILE RELATED FUNCTIONS ARE STORED HERE
from collections import Counter

#OPEN THE DXF FILES AND READ THE DATA AND COUNT THE NUMBER OF LINES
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

#COUNT THE ENTITIES FOR VALUES BELOW "0" WHICH SIGNIFIES AN OBJECT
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


#EXTRACTING THE NAMES OF INSERTS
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

#COUNT THE NUMBER OF BLOCKS
def count_blocks(file_path):
    blocks = extract_insert_names(
        file_path
    )
    filtered = []
    for block in blocks:
        if is_valid_block(block):
            filtered.append(block)
    return Counter(filtered)

#FILTER OUT ALL THE BLOCK NAMES THAT ARE NOY USED IN THE BOQ
#def clean_block_name(block_name):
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

#CHECK IF THE BLOCKS HAVE VALID NAMES
def is_valid_block(block_name):
    name = block_name.upper()
    if "|" in name:
        return False
    if "$" in name:
        return False
    if name.startswith("*"):
        return False
    if "DIM" in name:
        return False
    if "TITLE" in name:
        return False
    if name.startswith("G$"):
        return False
    if name.startswith("A$"):
        return False
    if "XREF" in name:
        return False
    if "LOGO" in name:
        return False
    if len(name)<=3:
        return False
    return True

#CLASSIFY ALL THE BLOCKS ACCORDING TO THEIR NAMES
def classify_blocks(file_path):
    blocks = extract_insert_names(
        file_path
    )
    valid_blocks = []
    ignored_blocks = []
    for block in blocks:
        if is_valid_block(block):
            valid_blocks.append(block)
        else:
            ignored_blocks.append(block)
    return (
        valid_blocks,
        ignored_blocks
    )

#EXTRACT THE TEXT OF THE ENTITIES
def extract_text_entities(file_path):
    texts = []
    with open(
            file_path,
            "r",
            errors="ignore"
    ) as f:
        lines = f.readlines()
    for i in range(len(lines)-5):
        if (
            lines[i].strip() == "0"
            and
            lines[i+1].strip() in (
                "TEXT",
                "MTEXT"
            )
        ):
            entity_type = lines[i+1].strip()
            for j in range(i, min(i+100, len(lines)-1)):
                if lines[j].strip() == "1":
                    text_value = lines[j+1].strip()
                    texts.append(
                        (
                            entity_type,
                            text_value
                        )
                    )
                    break
    return texts

def search_texts(
        texts,
        keyword
):
    results = []
    for text_type, value in texts:
        if keyword.upper() in value.upper():
            results.append(value)
    return results

#GET THE DESCRIPTION OF THE FIXTURES
def find_fixture_descriptions(texts):
    fixtures = []
    keywords = [
        "LIGHT",
        "FIXTURE",
        "SOCKET",
        "DB"
    ]
    for entity_type, value in texts:
        text_upper = value.upper()
        for keyword in keywords:
            if keyword in text_upper:
                fixtures.append(value)
                break
    return fixtures


#EXTRACT THE BLOCKS WITH LAYERS
def extract_blocks_with_layers(file_path):
    results = []
    with open(
            file_path,
            "r",
            errors="ignore"
    ) as f:
        lines = f.readlines()
    for i in range(len(lines)-1):
        if (
            lines[i].strip() == "0"
            and
            lines[i+1].strip() == "INSERT"
        ):
            block_name = ""
            layer_name = ""
            for j in range(i, min(i+100, len(lines)-1)):
                if (
                    not layer_name
                    and
                    lines[j].strip() == "8"
                ):
                    layer_name = lines[j+1].strip()
                if (
                    not block_name
                    and
                    lines[j].strip() == "2"
                ):
                    block_name = lines[j+1].strip()
                if (
                    block_name
                    and
                    layer_name
                ):
                    break
            if block_name:
                results.append(
                    (
                        block_name,
                        layer_name
                    )
                )
    return results

#EXTRACT ALL THE DETAILS FROM BLOCKS
def extract_block_details(file_path):
    blocks = []
    with open(
            file_path,
            "r",
            errors="ignore"
    ) as f:
        lines = f.readlines()
    for i in range(len(lines)-1):
        if (
            lines[i].strip() == "0"
            and
            lines[i+1].strip() == "INSERT"
        ):
            block_name = ""
            layer_name = ""
            x = 0.0
            y = 0.0
            rotation = 0.0
            for j in range(
                    i,
                    min(i+150, len(lines)-1)
            ):
                code = lines[j].strip()
                value = lines[j+1].strip()
                if (
                    not block_name
                    and
                    code == "2"
                ):
                    block_name = value
                elif (
                    not layer_name
                    and
                    code == "8"
                ):
                    layer_name = value
                elif code == "10":
                    try:
                        x = float(value)
                    except:
                        pass
                elif code == "20":
                    try:
                        y = float(value)
                    except:
                        pass
                elif code == "50":
                    try:
                        rotation = float(value)
                    except:
                        pass
            blocks.append(
                (
                    block_name,
                    layer_name,
                    x,
                    y,
                    rotation
                )
            )
    return blocks