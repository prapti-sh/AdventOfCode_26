# def is_valid(line, k):
#     groups = {}
#     for i in range(len(line)):
#         if line[i] != '?':
#             print(f"Checking character '{line[i]}' at index {i} for period {k}.")
#             print(f"Current groups: {groups}")
#             if groups.setdefault(i % k, line[i]) != line[i]:
#                 return False
#     return True

# def get_instruction_count(line):
#     print(f"Processing line: {line}")
#     line = line.strip('?')

#     unique_chars = set()
#     nQuestionMarks = 0
#     nQuestionMarksBetweenDigits = 0
#     count = 1

#     for i in range(len(line)):
#         print(f"Current character: {line[i]}")

#         if line[i] != '?':
#             unique_chars.add(line[i])
#             if nQuestionMarks > 0 and len(unique_chars) > 1 and line[i-1] == '?':
#                 print(f"Found {nQuestionMarks} question marks between digits.")
#                 nQuestionMarksBetweenDigits = min(nQuestionMarksBetweenDigits, nQuestionMarks) if nQuestionMarksBetweenDigits > 0 else nQuestionMarks
#             nQuestionMarks = 0

#         elif line[i] == "?":
#             nQuestionMarks += 1

#        # before
#     if len(unique_chars) > 0:
#         count = len(unique_chars) + nQuestionMarksBetweenDigits%len(unique_chars)

#     print(f"Unique characters: {unique_chars}, Count: {count}, Question marks between digits: {nQuestionMarksBetweenDigits}")

#     # after
#     if len(unique_chars) > 0:
#         count = len(unique_chars)
#         while not is_valid(line, count):
#             count += 1
#     return count

def min_instructions(code: str) -> int:
    """Smallest period p such that every residue class mod p has at most one known color."""
    n = len(code)
    for p in range(1, n + 1):
        ok = True
        for r in range(p):
            print(f"Checking residue class {r} for period {p}.")
            seen = None
            for i in range(r, n, p):
                c = code[i]
                if c == "?":
                    continue
                if seen is None:
                    seen = c
                elif seen != c:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return p
    return max(n, 1)



def main():

    total_count = 0
    line_str = ""

    with open("input.txt", "r") as f:
        for line in f:
            line = line.strip()
            count = min_instructions(line)
            # count = get_instruction_count(line)
            print(f"Count for line '{line}': {count}")
            total_count += count

            line_str += line

            


    print(f"Total count: {total_count}")

    # print(f"Line string total : min_instructions(line_str): {min_instructions(line_str)}")

        


if __name__ == "__main__":
    main()