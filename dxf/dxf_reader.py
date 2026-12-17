#ALL THE .DFX FILE RELATED FUNCTIONS ARE STORED HERE
from collections import Counter
from math import hypot, atan, sin
from collections import defaultdict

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

#Straight segments are measured from their coordinates.
#Curved segments are measured using their DXF bulge values.
#Closed polylines include the last-to-first segment.
#Colour 256 means ByLayer, not a specific circuit colour.
#The function reads the top-level ENTITIES section and does not expand nested block geometry.

# CALCULATE A POLYLINE SEGMENT LENGTH
def segment_length(p1, p2):
    x1, y1, bulge = p1
    x2, y2, _ = p2
    chord = hypot(x2 - x1, y2 - y1)
    if chord == 0:
        return 0.0
    if bulge == 0:
        return chord
    # CURVED SEGMENTS
    angle = abs(4 * atan(bulge))
    return chord * angle / (2 * sin(angle / 2))

# EXTRACT ALL LWPOLYLINE DETAILS
def extract_lwpolylines(file_path):
    results = []
    layer_colours = extract_layer_colours(file_path)
    with open(file_path, "r", errors="ignore") as f:
        lines = f.readlines()
    # CONVERT DXF LINES INTO CODE/VALUE PAIRS
    pairs = []
    for i in range(0, len(lines) - 1, 2):
        pairs.append((
            lines[i].strip(),
            lines[i + 1].strip()
        ))
    section = ""
    entity_type = None
    entity_data = []

#PROCESS THE LWPOLYLINE ENTITY
    def process_entity(data):
        if not data:
            return
        layer = "0"
        colour = 256
        handle = ""
        flags = 0
        points = []
        # READ EACH DXF GROUP CODE
        for code, value in data:
            if code == "8":
                layer = value
            elif code == "62":
                colour = int(value)
            elif code == "5":
                handle = value
            elif code == "70":
                flags = int(value)
            elif code == "10":
                points.append([float(value),0.0,0.0])
            elif code == "20" and points:
                points[-1][1] = float(value)
            elif code == "42" and points:
                points[-1][2] = float(value)

        # CALCULATE ALL THE CONNECTED SEGMENTS LENGTHS
        length = 0.0
        for i in range(len(points) - 1):
            length += segment_length(points[i],points[i + 1])

        # INCLUDE CLOSING SEGMENT IF CLOSED
        if flags & 1 and len(points) > 1:
            length += segment_length(
                points[-1],
                points[0]
            )
        layer_colour = layer_colours.get(layer, 7)
        effective_colour = get_effective_colour(colour,layer_colour)
        results.append({"handle": handle,"layer": layer,"colour": colour,"layer_colour": layer_colour,"effective_colour": effective_colour,"vertices": len(points), "length": length})
    for code, value in pairs:
        if code == "0" and value == "ENDSEC":
            if section == "ENTITIES" and entity_type == "LWPOLYLINE":
                process_entity(entity_data)
            section = ""
            entity_type = None
            entity_data = []
            continue
        if code == "2" and value == "ENTITIES" and not section:
            section = "ENTITIES"
            continue
        if section != "ENTITIES":
            continue
        if code == "0":
            if entity_type == "LWPOLYLINE":
                process_entity(entity_data)
            entity_type = value
            entity_data = []
        elif entity_type == "LWPOLYLINE":
            entity_data.append((code, value))
    return results

# SUM POLYLINE LENGTHS BY LAYER AND COLOUR
def polyline_summary(polylines):
    summary = defaultdict(lambda: {"count": 0,"length": 0.0})
    for item in polylines:
        key = (item["layer"], item["effective_colour"])
        summary[key]["count"] += 1
        summary[key]["length"] += item["length"]
    return dict(summary)

#FUNCTION TO EXTRACT THE LAYER COLOURS
def extract_layer_colours(file_path):
    layer_colours = {}
    with open(file_path, "r", errors="ignore") as f:
        lines = f.readlines()

    # CONVERT TO DXF GROUP-VALUE PAIRS
    pairs = []
    for i in range(0, len(lines) - 1, 2):
        pairs.append((
            lines[i].strip(),
            lines[i + 1].strip()
        ))
    section = ""
    table = ""
    layer_data = None
    def save_layer(data):
        if data is None:
            return
        name = None
        colour = 7
        for code, value in data:
            if code == "2":
                name = value
            elif code == "62":
                colour = int(value)
        if name is not None:
            layer_colours[name] = colour
    for code, value in pairs:
        if code == "0" and value == "ENDSEC":
            if layer_data is not None:
                save_layer(layer_data)
            section = ""
            table = ""
            layer_data = None
            continue
        if code == "0" and value == "SECTION":
            section = "PENDING"
            continue
        if section == "PENDING" and code == "2":
            section = value
            continue
        if section != "TABLES":
            continue
        if code == "0" and value == "TABLE":
            table = "PENDING"
            continue
        if table == "PENDING" and code == "2":
            table = value
            continue
        if code == "0" and value == "ENDTAB":
            if layer_data is not None:
                save_layer(layer_data)
            layer_data = None
            table = ""
            continue
        if table != "LAYER":
            continue
        if code == "0" and value == "LAYER":
            if layer_data is not None:
                save_layer(layer_data)
            layer_data = []
        elif layer_data is not None:
            layer_data.append((code, value))
    return layer_colours

#GETTING THE EFFECTIVE COLORS
def get_effective_colour(entity_colour, layer_colour):
    if entity_colour == 256:
        return layer_colour
    else:
        return entity_colour