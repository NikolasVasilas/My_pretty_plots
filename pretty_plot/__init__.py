"""pretty_plot: high-visibility matplotlib themes.

Drop-in matplotlib theming for any project: themes, regular / presenter /
paper modes, legends outside the plot, neon glow and zoomed insets.

Add new modules alongside ``theme.py`` and import them from here; the package is
meant to be installed editable (``pip install -e``), so edits take effect
without reinstalling.
"""

from .corner_titles import corner_titles
from .glow import GlowWarning, glow
from .legend import LegendSizeWarning, SquashedPlotWarning, legend
from .legend_split import legend_png, separate_legends
from .theme import (
    CYBER_PUNK,
    DEFAULT_MODE,
    DEFAULT_MONO,
    DEFAULT_SANS,
    DEFAULT_SERIF,
    DEFAULT_THEME,
    MATRIX,
    MODES,
    NEON,
    RESOLUTIONS,
    PASTEL,
    OKABE_ITO_DARK,
    WARM_PASTEL,
    THEMES,
    TRON,
    TRON_ORANGE,
    TRON_RED,
    apply_plot_theme,
    current_config,
    patch_errorbar,
    theme_config,
    use,
)
from .zoom import zoom_inset, zoom_lines

__version__ = "0.9.0"

__all__ = [
    "__version__",
    "DEFAULT_THEME",
    "DEFAULT_SANS",
    "DEFAULT_MONO",
    "DEFAULT_SERIF",
    "THEMES",
    "MODES",
    "RESOLUTIONS",
    "DEFAULT_MODE",
    "NEON",
    "PASTEL",
    "OKABE_ITO_DARK",
    "WARM_PASTEL",
    "TRON",
    "TRON_ORANGE",
    "TRON_RED",
    "CYBER_PUNK",
    "MATRIX",
    "apply_plot_theme",
    "patch_errorbar",
    "use",
    "theme_config",
    "current_config",
    "legend",
    "LegendSizeWarning",
    "SquashedPlotWarning",
    "corner_titles",
    "glow",
    "legend_png",
    "separate_legends",
    "GlowWarning",
    "zoom_inset",
    "zoom_lines",
]
