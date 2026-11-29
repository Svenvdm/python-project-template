import os
import sys

sys.path.insert(0, os.path.abspath("../src"))

extensions = [
	"sphinx.ext.autodoc",
	"sphinx.ext.napoleon"
]

# napoleon settings
napoleon_google_docstring = True
napoleon_include_init_with_doc = True

# use read the docs theme
html_theme = "sphinx_rtd_theme"
