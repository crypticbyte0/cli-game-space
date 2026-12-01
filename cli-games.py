# -*- mode: python -*-

block_cipher = None

import PyInstaller.building.build_main
import sys

a = Analysis(
    ['main.py'],
    pathex=['/mnt/e/sharwanand k a/python/work/cli game space'],
    binaries=[],
    clean=True,
    copy=None,
    exclude_binaries=True,
    flexiblespecs=True,
    logger=None,
)

pyz = PYZ(a.ascii_packages, a.pure_packages, cipher=block_cipher)

exe = EXE(
    pyz.a,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.collect_subscripts,
    exclude_binaries=True,
    name='cli-games',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=True,
    icon=None,
    distribution_name='cli-games',
    solve_dist_issues=False,
    outpath='/mnt/e/sharwanand k a/python/work/cli game space/dist',
    target_arch=None,
    auto_append_script=None,
)

if __name__ == '__main__':
    PyInstaller.building.build_main._run_build(a, exe, pyz, patch_files=None, net_prepare=None, **vars(sys.argv))