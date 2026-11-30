import math
import matplotlib.pyplot as plt

def build_tree(depth, max_depth, node_name="Root"):
    if depth == max_depth:
        val = int(input(f"Enter leaf value for {node_name}: "))
        return val
    num_children = int(input(f"Enter number of children for {node_name} (Depth {depth}): "))
    children = {}
    for i in range(num_children):
        child_name = f"{node_name}->C{i+1}"
        children[child_name] = build_tree(depth + 1, max_depth, child_name)
    return children

def alpha_beta_search(node, alpha, beta, is_max, path, pruned_edges, node_values):
    curr_name = path[-1]
    if not isinstance(node, dict):
        node_values[curr_name] = node
        return node, path

    if is_max:
        v = -math.inf
        best_path = []
        children = list(node.items())
        for i, (name, child) in enumerate(children):
            val, current_path = alpha_beta_search(child, alpha, beta, False, path + [name], pruned_edges, node_values)
            if val > v:
                v = val
                best_path = current_path
            if v >= beta:
                for p_name, _ in children[i+1:]:
                    pruned_edges.add((curr_name, p_name))
                node_values[curr_name] = v
                return v, best_path
            alpha = max(alpha, v)
        node_values[curr_name] = v
        return v, best_path
    else:
        v = math.inf
        best_path = []
        children = list(node.items())
        for i, (name, child) in enumerate(children):
            val, current_path = alpha_beta_search(child, alpha, beta, True, path + [name], pruned_edges, node_values)
            if val < v:
                v = val
                best_path = current_path
            if v <= alpha:
                for p_name, _ in children[i+1:]:
                    pruned_edges.add((curr_name, p_name))
                node_values[curr_name] = v
                return v, best_path
            beta = min(beta, v)
        node_values[curr_name] = v
        return v, best_path

def compute_positions(node, name="Root", depth=0, x_left=0.0, x_right=1.0, pos=None, edges=None):
    if pos is None:
        pos = {}
    if edges is None:
        edges = []
    pos[name] = ((x_left + x_right) / 2.0, -depth)
    if isinstance(node, dict):
        children = list(node.items())
        n = len(children)
        step = (x_right - x_left) / n
        for i, (child_name, child_node) in enumerate(children):
            edges.append((name, child_name))
            compute_positions(child_node, child_name, depth + 1, x_left + i * step, x_left + (i + 1) * step, pos, edges)
    return pos, edges

def plot_tree(tree, optimal_path, pruned_edges, node_values, is_max_root):
    pos, edges = compute_positions(tree)
    optimal_edges = {(optimal_path[i], optimal_path[i+1]) for i in range(len(optimal_path) - 1)}
    optimal_nodes = set(optimal_path)

    fig, ax = plt.subplots(figsize=(12, 7))

    for parent, child in edges:
        x1, y1 = pos[parent]
        x2, y2 = pos[child]
        if (parent, child) in optimal_edges:
            ax.plot([x1, x2], [y1, y2], color="green", linewidth=3.0, zorder=1)
        elif (parent, child) in pruned_edges:
            ax.plot([x1, x2], [y1, y2], color="red", linestyle="--", linewidth=2.0, zorder=1)
            mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0
            ax.text(mx, my, "//", color="red", fontsize=14, fontweight="bold", ha="center", va="center", zorder=3)
        else:
            ax.plot([x1, x2], [y1, y2], color="gray", linewidth=1.2, zorder=1)

    for node, (x, y) in pos.items():
        depth = int(-y)
        is_max_level = is_max_root if depth % 2 == 0 else not is_max_root
        marker = "s" if is_max_level else "o"
        color = "#90EE90" if node in optimal_nodes else "#ADD8E6"

        ax.scatter(x, y, s=1600, marker=marker, color=color, edgecolors="black", linewidths=1.5, zorder=2)

        short_name = node.split("->")[-1]
        val_text = node_values[node] if node in node_values else "X"
        ax.text(x, y, f"{short_name}\n({val_text})", fontsize=9, fontweight="bold", ha="center", va="center", zorder=4)

    ax.set_title("Alpha-Beta Pruning (Squares = MAX | Circles = MIN | Green = Optimal | Red // = Pruned)", fontsize=11, fontweight="bold")
    ax.axis("off")
    plt.tight_layout()
    plt.show()

def main():
    max_depth = int(input("Enter total depth of the game tree: "))
    mode = input("Start root as MAX or MIN? (MAX/MIN): ").strip().upper()
    is_max_root = (mode == "MAX")

    tree = build_tree(0, max_depth)
    pruned_edges = set()
    node_values = {}

    optimal_value, optimal_path = alpha_beta_search(tree, -math.inf, math.inf, is_max_root, ["Root"], pruned_edges, node_values)

    print(f"\nOptimal Root Value: {optimal_value}")
    print(f"Optimal Path: {' -> '.join(optimal_path)}")
    print(f"Pruned Branches: {list(pruned_edges)}")
    print("ANISH SARANATH \n1WN24CS041")
    plot_tree(tree, optimal_path, pruned_edges, node_values, is_max_root)
    
if __name__ == "__main__":
    main()
