"""Logged check behind DESIGN § 4's system line: does the pinned loader hold C3's stored record at N = 32, eps = 2?
Run once from the MIT checkout named in sources/pins.json; its output is tools/loader_check.out. Reads only the loader."""
import sys, os
W = sys.argv[1]
sys.path.insert(0, os.path.join(W, 'files/tools/files/openwave/files/m8-20-1/run'))
import loader as ld
for N in (16, 32):
    p = ld.load('C3', N, 2.0)
    print('C3 eps=2 N=%d: groups %s, lam %.4f, duration %.3f' % (N, [(g['cls'], g['size']) for g in p.groups], float(p.lam), float(ld.duration(p))))
