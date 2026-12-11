# -*- coding: utf-8 -*-
"""一次重建全站（中文 site/ ＋ 英文 site/en/）：python _build/build_all.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pages_main, pages_products, pages_info, pages_news  # noqa: F401  中文
import pages_en_main, pages_en_info  # noqa: F401  English
