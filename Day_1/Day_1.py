
def main():
    ids = {}

    input_file = "input.txt"
    with open(input_file, "r") as f:
        lines = f.readlines()
        for line in lines:
            line = line.strip()
            if line:
                id_value = int(line)
                ids[id_value] = ids.get(id_value, 0) + 1

    sorted_keys = sorted(ids, key=ids.get, reverse=True)
    most_common = 1
    least_common = 1
    for key in sorted_keys[:3]:
        most_common *= key

    for key in sorted_keys[-3:]:
        least_common *= key
    return most_common, least_common

if __name__ == "__main__":
    most_common, least_common = main()
    print(most_common)
    print(least_common)

    
    


    





    