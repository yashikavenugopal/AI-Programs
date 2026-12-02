def minimax(depth, node, maximizing, alpha, beta):

    if depth == 3:
        return values[node]

    if maximizing:
        best = -9999

        for i in range(2):
            val = minimax(depth + 1, node * 2 + i,
                          False, alpha, beta)

            best = max(best, val)
            alpha = max(alpha, best)

            if alpha >= beta:
                break

        return best

    else:
        best = 9999

        for i in range(2):
            val = minimax(depth + 1, node * 2 + i,
                          True, alpha, beta)

            best = min(best, val)
            beta = min(beta, best)

            if alpha >= beta:
                break

        return best


values = list(map(int, input("Enter 8 leaf values: ").split()))

if len(values) != 8:
    print("Enter exactly 8 values")

else:
    result = minimax(0, 0, True, -9999, 9999)

    print("Optimal Value:", result)