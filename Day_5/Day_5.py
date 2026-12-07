
def get_nums(ops):
    ans = set([0])
    result = set([0])
    level = 1


# Part 1
    # while level < 4:
    #     temp = set()
    #     for n in result:
    #         temp = temp.union(calculate(ops, n, ans))
    #     result = temp
    #     ans = ans.union(temp)
    #     level += 1

########################################################

# Part 2 
    while result:
        temp = set()
        for n in result:
            temp = temp.union(calculate(ops, n, ans))
        result = temp
        ans = ans.union(temp)

    return ans

def calculate(ops, current, result):
    ans = set()
    for op in ops:
        if op.isdigit():
            n = (current * 10) + int(op)
        elif '*' in op:
            op = int(op.strip("*"))
            n = current * op
        elif  '/' in op:
            op = int(op.strip("/"))
            n = current//op
        elif '->' in op:
            left, right = op.split("->")
            n = int(str(current).replace(left, right))
        elif op == "oct":
            n = int(oct(current).lstrip("0o") or 0)
        elif op == "bksp":
            n = current//10

        if len(str(n)) > 4:
            n = current
        ans.add(n)


    return ans - result
            

if __name__ == "__main__":

    ops = []
    ans = 0
    with open("input.txt", "r") as f:
        for line in f:
            line = line.strip()
            ops = line[1:-1].split("] [")
            print(f"Ops: {ops}")

    nums = get_nums(ops)

    ans = sum(nums)
    print(ans)





