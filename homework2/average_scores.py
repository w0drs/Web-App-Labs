def compute_average_scores(scores):
    """Вычисление средних баллов каждого студента"""
    if not scores:
        return ()

    n_students = len(scores[0])
    n_subjects = len(scores)

    averages = []

    for student_idx in range(n_students):
        total = 0
        for subject_idx in range(n_subjects):
            total += scores[subject_idx][student_idx]
        averages.append(total / n_subjects)

    return tuple(averages)


if __name__ == '__main__':
    n, x = map(int, input().split())

    scores = []
    for _ in range(x):
        row = list(map(float, input().split()))
        scores.append(tuple(row))

    averages = compute_average_scores(scores)

    for avg in averages:
        print(f"{avg:.1f}")