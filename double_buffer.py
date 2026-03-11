#!/usr/bin/env python3
"""Double buffering pattern — zero dependencies."""

class DoubleBuffer:
    def __init__(self, size=0):
        self.front = [0]*size; self.back = [0]*size
    def write(self, idx, val):
        self.back[idx] = val
    def read(self, idx):
        return self.front[idx]
    def swap(self):
        self.front, self.back = self.back, self.front
        self.back = self.front[:]  # copy front to back for next frame
    def __len__(self):
        return len(self.front)

class FrameBuffer:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.buf = DoubleBuffer(w*h)
    def set_pixel(self, x, y, val):
        self.buf.write(y*self.w+x, val)
    def get_pixel(self, x, y):
        return self.buf.read(y*self.w+x)
    def present(self):
        self.buf.swap()

def test():
    db = DoubleBuffer(4)
    db.write(0, 42); db.write(1, 99)
    assert db.read(0) == 0  # front unchanged
    db.swap()
    assert db.read(0) == 42 and db.read(1) == 99
    fb = FrameBuffer(3, 3)
    fb.set_pixel(1, 1, 255)
    assert fb.get_pixel(1, 1) == 0  # not presented yet
    fb.present()
    assert fb.get_pixel(1, 1) == 255
    print("All tests passed!")

if __name__ == "__main__": test()
