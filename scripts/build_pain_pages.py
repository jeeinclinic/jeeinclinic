# -*- coding: utf-8 -*-
"""(호환용) 예전에는 통증 부위·병명 '준비 중' 페이지를 만들었다.
지금은 build_menu_pages.sync() 가 공개된 항목만 모아 목록 페이지를 자동으로 만든다.
"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
import build_menu_pages as bmp  # noqa: E402

if __name__ == "__main__":
    bmp.sync()
