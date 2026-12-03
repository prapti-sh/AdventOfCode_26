from collections import Counter

def calculate_distance(line, colors):
    start = colors['r']
    ans = 0

    for char in line:
        end = colors[char]
        if end - start > 0:
            ans += end - start
        else:
            ans += 6 + end - start
        start = end

    print(ans)

def main():

    input_file = "input.txt"
    colors = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
    order = ['r', 'v', 'b', 'g', 'y', 'o']
    ans = 0
    char_counts = Counter()


    with open(input_file, "r") as f:
        line = f.readline().strip()
        calculate_distance(line, colors)

        for char in line:
            char_counts[char] += 1

        generated_string = "".join(char * char_counts[char] for char in order)
        calculate_distance(generated_string, colors)


if __name__ == "__main__":
    main()



            

        