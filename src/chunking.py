import re


def is_heading(line):
    line = line.strip()

    short_heading = (
        len(line) < 40
        and not line.endswith(".")
    )

    numbered_heading = bool(
        re.match(r"^\d+\.", line)
    )

    return short_heading or numbered_heading


def create_chunks(text, source):
    lines = text.split("\n")

    chunks = []
    current_section = []

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if line == "Employee Policy Document":
            continue

        if is_heading(line):

            if current_section:
                chunks.append({
    "text": " ".join(current_section),
    "source": source
})

            current_section = [line]

        else:

            if current_section:
                current_section.append(line)

    if current_section:
        chunks.append({
    "text": " ".join(current_section),
    "source": source
})

    return chunks