"""Show every legend as its own image under its figure, so it can be dragged into slides on its own.

``separate_legends(True)`` hooks IPython's display (so plt.show, the end of a cell and display(fig) all work): before a figure is shown, each of its legends
(axes legends and figure legends) is drawn alone (same fonts, frame and background) and removed from the figure; the
figure is shown first, then one image per legend. Files written with ``savefig`` before the figure is shown still
include their legends.
"""

import base64
import io
import os

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_agg import RendererAgg
from matplotlib.colors import to_rgba
from matplotlib.figure import Figure

_STATE = {"on": False, "dpi": 200, "save_dir": None, "n": 0, "installed": False, "pending": []}


def legend_png(fig, leg, dpi=200, pad=0.06):
    """PNG bytes of one legend of ``fig`` drawn alone on the figure background, cropped to the legend (pad in inches)."""
    old_dpi = fig.dpi
    try:
        fig.dpi = dpi
        fig.canvas.draw()                                   # layout and legend placement at this dpi
        bb = leg.get_window_extent(fig.canvas.get_renderer()).padded(pad * dpi)
        r = RendererAgg(int(np.ceil(bb.width)), int(np.ceil(bb.height)), dpi)   # a canvas of the legend's own size, so
        buf = np.asarray(r.buffer_rgba())                                       # a legend outside the figure isn't cut
        buf[:] = (np.array(to_rgba(fig.get_facecolor())) * 255).astype(np.uint8)
        box = leg._legend_box                               # shift the legend to the origin of that canvas
        find = box._offset
        box.set_offset(lambda *a, **k: (lambda o: (o[0] - bb.x0, o[1] - bb.y0))(find(*a, **k)))
        try:
            leg.draw(r)
        finally:
            box.set_offset(find)
        img = buf.copy()
    finally:
        fig.dpi = old_dpi
    out = io.BytesIO()
    plt.imsave(out, img, format="png", dpi=dpi)
    return out.getvalue(), img.shape[1] * old_dpi / dpi


def _figure_legends(fig):
    legs = [ax.get_legend() for ax in fig.axes if ax.get_legend() is not None] + list(fig.legends)
    return [leg for leg in legs if leg.get_visible()]


def _install(ip):
    """Hook IPython's display: any figure shown (plt.show, the end of a cell, or display(fig) by hand) has its legends
    cut out before it is formatted, and they are published as separate images right after it."""
    fmt, pub = ip.display_formatter, ip.display_pub
    orig_format, orig_publish = fmt.format, pub.publish

    def format(obj, *args, **kwargs):
        if _STATE["on"] and isinstance(obj, Figure):
            legs = _figure_legends(obj)
            if legs:
                _STATE["pending"] += [legend_png(obj, leg, _STATE["dpi"]) for leg in legs]
                for leg in legs:
                    leg.remove()
        return orig_format(obj, *args, **kwargs)

    def publish(data, metadata=None, *args, **kwargs):
        out = orig_publish(data, metadata, *args, **kwargs)
        while _STATE["pending"]:
            png, width = _STATE["pending"].pop(0)
            orig_publish({"image/png": base64.b64encode(png).decode("ascii"), "text/plain": "<legend>"},
                         {"image/png": {"width": int(width)}})
            if _STATE["save_dir"]:
                _STATE["n"] += 1
                with open(os.path.join(_STATE["save_dir"], f"legend_{_STATE['n']:03d}.png"), "wb") as f:
                    f.write(png)
        return out

    fmt.format, pub.publish = format, publish


def separate_legends(on=True, dpi=200, save_dir=None):
    """Turn the separate legend images on/off for the notebook.

    dpi: resolution of the legend images. save_dir: if given, each legend is also written there as legend_NNN.png.
    """
    try:
        from IPython import get_ipython
    except ImportError:
        return
    ip = get_ipython()
    if ip is None:
        return
    if not _STATE["installed"]:
        _install(ip)
        _STATE["installed"] = True
    if save_dir:
        os.makedirs(save_dir, exist_ok=True)
    _STATE.update(on=bool(on), dpi=dpi, save_dir=save_dir)
