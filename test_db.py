from database.db_manager import get_all_drawings

from dxf.dxf_reader import (
    extract_text_entities,
    find_fixture_descriptions
)

drawings = get_all_drawings()

for drawing in drawings:

    drawing_id = drawing[0]
    drawing_name = drawing[1]
    drawing_path = drawing[2]

    print()
    print("=" * 60)
    print(f"Drawing : {drawing_name}")
    print("=" * 60)

    texts = extract_text_entities(
        drawing_path
    )

    print()
    print(
        f"TEXT FOUND : {len(texts)}"
    )

    fixtures = find_fixture_descriptions(
        texts
    )

    print()
    print(
        f"FIXTURE RELATED TEXT FOUND : {len(fixtures)}"
    )

    print()
    print("FIRST 50 RESULTS")
    print()

    for item in fixtures[:50]:

        print(item)