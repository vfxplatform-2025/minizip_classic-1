# -*- coding: utf-8 -*-

import os
import sys
import shutil
import subprocess

def run(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, cwd=cwd, shell=True, check=True)

def ensure_mz(src_dir):
    """
    mz.h 는 이미 source 폴더에 있으므로,
    mz.c 만 아래 URL에서 받아옵니다.
    """
    url = "https://raw.githubusercontent.com/simdsoft/mz12/master/minizip.c"
    dst = os.path.join(src_dir, "mz.c")
    print(f"🔁 Fetching mz.c → {dst}")
    try:
        run(f"curl -fsSL -o {dst} {url}")
    except subprocess.CalledProcessError:
        sys.exit(f"❌ mz.c 다운로드 실패: {url}")
    if not os.path.isfile(dst) or os.path.getsize(dst) < 100:
        sys.exit(f"❌ mz.c 파일이 비어 있거나 손상됨: {dst}")
    print("✅ mz.c 다운로드 완료")

def rewrite_paths_in_file(path, old, new):
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    if old in text:
        text = text.replace(old, new)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"✂ Rewrote in {os.path.basename(path)}: {old} → {new}")

def build(source_path, build_path, install_path, targets):
    version      = os.environ.get("REZ_BUILD_PROJECT_VERSION", "1.2.13")
    script_dir   = os.path.dirname(__file__)
    src_dir      = os.path.join(script_dir, "source")
    raw_install  = install_path
    # `/home/m83/packages` → `/core/Linux/APPZ/packages` 치환
    install_root = raw_install.replace("/home/m83/packages", "/core/Linux/APPZ/packages")
    inc_dir      = os.path.join(install_root, "include", "minizip")
    lib_dir      = os.path.join(install_root, "lib")
    pc_dir       = os.path.join(lib_dir, "pkgconfig")

    # 1) 클린업 & 디렉터리 생성
    if "install" in targets:
        shutil.rmtree(install_root, ignore_errors=True)
    os.makedirs(inc_dir, exist_ok=True)
    os.makedirs(lib_dir, exist_ok=True)
    os.makedirs(pc_dir, exist_ok=True)

    # 2) 헤더 복사
    print(f"📂 Copying headers → {inc_dir}")
    for hdr in ("zip.h", "unzip.h", "ioapi.h"):
        src = os.path.join(src_dir, hdr)
        if not os.path.isfile(src):
            sys.exit(f"❌ 헤더 누락: {src}")
        shutil.copy(src, inc_dir)

    # 3) mz.c 확보
    ensure_mz(src_dir)

    # 4) .c 컴파일 & 정적 라이브러리 생성
    print("🔧 Compiling and archiving libminizip.a")
    objs = []
    for c in ("mz.c", "zip.c", "unzip.c", "ioapi.c"):
        src = os.path.join(src_dir, c)
        if not os.path.isfile(src):
            sys.exit(f"❌ 소스 누락: {src}")
        obj = os.path.splitext(c)[0] + ".o"
        run(f"gcc -c {src} -fPIC -I{inc_dir} -o {obj}")
        objs.append(obj)
    run(f"ar rcs libminizip.a {' '.join(objs)}")

    # 5) 라이브러리 설치
    print(f"📦 Installing libminizip.a → {lib_dir}")
    shutil.copy("libminizip.a", lib_dir)

    # 6) pkg-config 파일 생성
    pc_file = os.path.join(pc_dir, "minizip.pc")
    print(f"📄 Writing pkg-config → {pc_file}")
    with open(pc_file, "w", encoding="utf-8") as f:
        f.write(f"""\
prefix={install_root}
libdir=${{prefix}}/lib
includedir=${{prefix}}/include/minizip

Name: minizip
Description: Classic Minizip static library
Version: {version}
Cflags: -I${{includedir}}
Libs: -L${{libdir}} -lminizip
""")

    # 7) 경로 치환 (home → core)
    rewrite_paths_in_file(pc_file, "/home/m83/packages", "/core/Linux/APPZ/packages")

    # 8) package.py 복사
    pkg_src = os.path.join(script_dir, "package.py")
    pkg_dst = os.path.join(install_root, "package.py")
    if os.path.isfile(pkg_src):
        shutil.copy(pkg_src, pkg_dst)
        print(f"📄 Copied package.py → {pkg_dst}")

    print(f"✅ minizip_classic-{version} build & install 완료: {install_root}")

if __name__ == "__main__":
    build(
        source_path   = os.environ.get("REZ_BUILD_SOURCE_PATH", ""),
        build_path    = os.environ.get("REZ_BUILD_PATH", ""),
        install_path  = os.environ.get("REZ_BUILD_INSTALL_PATH", ""),
        targets       = sys.argv[1:]
    )

