from database.db_manager import get_all_drawings
from dxf.dxf_reader import entity_summary,extract_insert_names
from dxf.dxf_reader import count_blocks

drawings = get_all_drawings()
for drawing in drawings:
    drawing_name = drawing[1]
    drawing_path = drawing[2]
    blocks = extract_insert_names(drawing_path)
    counter = count_blocks(
    drawing_path
)
print()
print("Top 100 Blocks")
for name, qty in counter.most_common(100):
    print(
        name,
        qty
    )