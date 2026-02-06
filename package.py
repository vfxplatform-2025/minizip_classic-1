# -*- coding: utf-8 -*-
name        = "minizip_classic"
version     = "1.2.13"
authors     = ["M83"]
description = "Classic Minizip headers + static library for Chromium/QtWebEngine"

build_requires = [
    "gcc-11.5.0",
    "python-3.13.2",
    # 필요 시 "zlib-1.2.13"
]

requires = [
    # 헤더+정적 라이브러리-only 이므로 런타임 의존 없음
]

build_command = "python {root}/rezbuild.py install"

def commands():
    env.CPATH.append("{root}/include/minizip")
    env.LD_LIBRARY_PATH.append("{root}/lib")
    env.PKG_CONFIG_PATH.append("{root}/lib/pkgconfig")

