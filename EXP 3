def alpha_beta(node, alpha, beta, maximizing):
    if isinstance(node, int):
        return node

    if maximizing:
        val = float('-inf')
        for child in node:
            val = max(val, alpha_beta(child, alpha, beta, False))
            alpha = max(alpha, val)
            if alpha >= beta:
                break
        return val
    else:
        val = float('inf')
        for child in node:
            val = min(val, alpha_beta(child, alpha, beta, True))
            beta = min(beta, val)
            if alpha >= beta:
                break
        return val

tree = [[3, 5], [2, 9]]
moves = ['A', 'B']

vals = [alpha_beta(branch, float('-inf'), float('inf'), False) for branch in tree]
best = max(vals)

print("Best value for MAX:", best)
print("Optimal move:", moves[vals.index(best)])
