import matplotlib.pyplot as plt

plt.ion()
fig, ax = plt.subplots()
try:
    fig.canvas.manager.set_window_title('training plot')
except Exception:
    pass
plt.show(block=False)


def plot(scores, mean_scores):
    ax.clear()
    ax.set_title('training')
    ax.set_xlabel('number of games')
    ax.set_ylabel('scores')
    if scores:
        ax.plot(scores, 'bo-', label='score')
    if mean_scores:
        ax.plot(mean_scores, 'ro-', label='mean score')
    ax.legend(loc='upper left')
    if scores or mean_scores:
        all_values = []
        if scores:
            all_values.extend(scores)
        if mean_scores:
            all_values.extend(mean_scores)
        ax.set_ylim(0, max(all_values) * 1.1 + 1)
        ax.set_xlim(0, max(len(scores), len(mean_scores), 1) - 1)
    if scores:
        ax.text(len(scores)-1, scores[-1], str(scores[-1]), fontsize=9, color='blue')
    if mean_scores:
        ax.text(len(mean_scores)-1, mean_scores[-1], str(mean_scores[-1]), fontsize=9, color='red')
    fig.canvas.draw()
    fig.canvas.flush_events()
    plt.pause(0.001)
  