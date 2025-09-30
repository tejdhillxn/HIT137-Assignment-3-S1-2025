#!/usr/bin/env python
# coding: utf-8

# In[ ]:


get_ipython().run_cell_magic('writefile', 'utils.py', 'import functools\n\n# Decorator variation\ndef ensure_file(func):\n    @functools.wraps(func)\n    def wrapped(*args, **kwargs):\n        if not args[1]:\n            raise FileNotFoundError("No input file given.")\n        return func(*args, **kwargs)\n    return wrapped\n')

