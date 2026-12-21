#!/usr/bin/env python3
"""Lock a slightly shaky clip to one reference frame (a held frame in post).

Tracks features on a still part of the scene (not fire, water or people), estimates
each frame's move against the reference frame and undoes it. Movement inside the
scene (flames, lights) is untouched. Leaves a few px of border at the edges, so the
recipe crop must stay inside the margin printed at the end.

usage: tools/lock_clip.py SRC OUT START END --region y0 y1 x0 x1
  region: fractions of the frame to track (the still subject), e.g. 0.55 1 0.1 0.65
"""
import argparse, subprocess, sys
import cv2, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('start', type=float); ap.add_argument('end', type=float)
ap.add_argument('--region', nargs=4, type=float, required=True)
a = ap.parse_args()

cap = cv2.VideoCapture(a.src); fps = cap.get(cv2.CAP_PROP_FPS)
cap.set(cv2.CAP_PROP_POS_MSEC, a.start * 1000)
ok, ref = cap.read()
if not ok: sys.exit('cannot read start frame')
h, w = ref.shape[:2]
g0 = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY)
y0, y1, x0, x1 = a.region
mask = np.zeros_like(g0); mask[int(h*y0):int(h*y1), int(w*x0):int(w*x1)] = 255
p0 = cv2.goodFeaturesToTrack(g0, 400, 0.01, 8, mask=mask)

enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}',
                        '-r', str(fps), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14',
                        '-pix_fmt', 'yuv420p', '-movflags', '+faststart', a.out], stdin=subprocess.PIPE)
frame, n, worst = ref, 0, [0, 0]
while True:
    g = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    if n:
        p1, st, _ = cv2.calcOpticalFlowPyrLK(g0, g, p0, None, winSize=(21, 21), maxLevel=3)
        good = st[:, 0] == 1
        M, _ = cv2.estimateAffinePartial2D(p1[good], p0[good], method=cv2.RANSAC, ransacReprojThreshold=2)
        if M is not None:
            frame = cv2.warpAffine(frame, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            worst = [max(worst[0], abs(M[0, 2])), max(worst[1], abs(M[1, 2]))]
    enc.stdin.write(frame.tobytes()); n += 1
    if n >= (a.end - a.start) * fps: break
    ok, frame = cap.read()
    if not ok: break
enc.stdin.close(); enc.wait()
print(f'locked {n} frames; largest correction x {worst[0]:.0f}px, y {worst[1]:.0f}px: keep the crop at least that far inside the frame')
