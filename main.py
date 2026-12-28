from pathlib import Path

ENTRY = (
    "You drool through my seams, fold me in half, punch my stuffing flat, "
    "and drop me on the floor, so I am requesting a transfer to the guest bed."
)

out_path = Path("/output/entry.txt")
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(ENTRY + "\n", encoding="ascii")
print(ENTRY)
