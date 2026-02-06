#!/bin/bash
gcc -c zip.c unzip.c ioapi.c -I. -fPIC
ar rcs libminizip.a zip.o unzip.o ioapi.o
mkdir -p $INSTALL_ROOT/lib
cp libminizip.a $INSTALL_ROOT/lib/
