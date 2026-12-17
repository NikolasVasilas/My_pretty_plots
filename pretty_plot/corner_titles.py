"""Two-line titles for corner.corner figures that never run into a neighbouring panel."""

import matplotlib.pyplot as plt


def corner_titles(fig=None, sep=' = ', min_fontsize=8, linespacing=1.25):
    """Put each corner title on two lines (label, then value with errors) and shrink it until it is no wider than its panel.

    Call it after fig.subplots_adjust(...) and before plt.show() / savefig, since the check uses the final panel sizes.
    """
    fig = fig or plt.gcf()
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    for ax in fig.axes:
        t = ax.title
        s = t.get_text()
        if not s:
            continue
        if sep in s and '\n' not in s:
            t.set_text(s.replace(sep, '\n', 1))
        t.set_linespacing(linespacing)
        w_ax = ax.get_window_extent(r).width
        while t.get_window_extent(r).width > w_ax and t.get_fontsize() > min_fontsize:
            t.set_fontsize(t.get_fontsize() - 0.5)
    return fig
