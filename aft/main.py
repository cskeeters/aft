import os
import sys
from pypdf import PdfReader

def usage() -> None:
    print("Usage:", sys.argv[0], " <in.pdf>")

# PDF standard requies lines to be separated with '\r'.  Switch to the native newline.
def native_newline(s: str) -> str:
    lines = s.splitlines()
    return os.linesep.join(lines)

def main() -> None:
    if len(sys.argv) != 2:
        usage()
        sys.exit(1)

    # Load your locked or digitally signed PDF
    reader = PdfReader(sys.argv[1])

    # Retrieve the raw interactive form field data dictionary
    fields = reader.get_fields()

    if fields:
        print(f"{'FIELD NAME':<35} | {'VALUE'}")
        print("-" * 60)
        for field_name, field in fields.items():
            value = field.value

            if field.field_type == "/Tx":
                first = True
                for line in value.splitlines():
                    if first:
                        first = False
                        print(f"{field_name:<35} | {line}")
                    else:
                        print(f"{' ':<35} | {line}")
            elif field.field_type == "/Btn":
                print(f"{field_name:<35} | {value}")
            else: # for unknown field types, just print the type
                print(f"{field_name:<35} | {field.field_type}")
    else:
        print("No interactive form data fields found in the document structure.")
