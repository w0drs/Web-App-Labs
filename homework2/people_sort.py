def person_lister(f):
    def inner(people):
        indexed_people = [(i, p) for i, p in enumerate(people)]
        sorted_people = sorted(indexed_people, key=lambda x: (int(x[1][2]), x[0]))
        return [f(p[1]) for p in sorted_people]
    return inner

@person_lister
def name_format(person):
    return ("Mr. " if person[3] == "M" else "Ms. ") + person[0] + " " + person[1]

if __name__ == '__main__':
    people = [input().split() for i in range(int(input()))]
    print(*name_format(people), sep='\n')