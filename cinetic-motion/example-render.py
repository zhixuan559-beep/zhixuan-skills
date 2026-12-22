#!/usr/bin/env python3
"""代码动效片最小完整示例：逐帧画字效发布片，PIL 画帧 + numpy 合成配乐 + FFmpeg 编码。
改法：改下面 BEATS 的文案、配色、时长，重跑就出新片，不用整条重生成。
依赖：Python 3.10+、pillow、numpy、系统装有 ffmpeg。
跑法：python3 example-render.py out.mp4
实测：1280x720@30、12秒，普通机器几秒渲染完（见 SKILL.md 实测记录）。
"""
import math, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR = 1280, 720, 30, 12.0
BG = (10, 10, 14); INK = (245, 243, 238); CORAL = (255, 107, 87); COBALT = (90, 140, 255)
# 字体路径按你的系统改；找不到就换成任意无衬线字体文件
FONT = "/usr/share/fonts/truetype/noto/NotoSans-Medium.ttf"
FONT_R = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"

def font(size, regular=False):
    return ImageFont.truetype(FONT_R if regular else FONT, size)

def ease(t):  # cubic out：快进慢停
    t = min(max(t, 0), 1); return 1 - (1 - t) ** 3

def text_w(draw, s, f):
    b = draw.textbbox((0, 0), s, font=f); return b[2] - b[0]

def draw_line(img, parts, cy, alpha=1.0, size=64):
    """parts: [(文字, 颜色)] 作为一整行居中画。一个阅读位置，基线稳住。"""
    d = ImageDraw.Draw(img, "RGBA"); f = font(size)
    total = sum(text_w(d, s, f) for s, _ in parts)
    x = (W - total) / 2
    for s, c in parts:
        d.text((x, cy), s, font=f, fill=c + (int(255 * alpha),), anchor="lm")
        x += text_w(d, s, f)

# 节拍表：(开始秒, 结束秒, [(文字,颜色)...]) —— 切镜保留共同词、只换后半句，眼睛不用重新找
BEATS = [
    (0.0, 2.6, [("AI that ", INK), ("remembers.", CORAL)]),
    (2.6, 5.2, [("Skills that ", INK), ("evolve.", COBALT)]),
    (5.2, 7.8, [("Motion from ", INK), ("code.", CORAL)]),
]
END_TITLE = [("your", INK), ("-product", CORAL)]   # 结尾落版：改成你的产品名
END_SUB = "example.com"                            # 改成你的地址/一句话
END_TAG = "memory  ·  self-improvement  ·  motion design"

def frame(t):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img, "RGBA")
    # 背景圆点网格缓慢漂移：画面永远在动，没有死停
    off = int(t * 12) % 48
    for gx in range(-48 + off, W, 48):
        for gy in range(24, H, 48):
            d.ellipse([gx, gy, gx + 2, gy + 2], fill=(255, 255, 255, 14))
    if t < 7.8:
        for start, end, parts in BEATS:
            if start <= t < end:
                lt = t - start
                a_in = ease(lt / 0.45)
                a_out = 1 - ease((lt - (end - start - 0.35)) / 0.35) if lt > end - start - 0.35 else 1
                alpha = min(a_in, a_out)
                dy = (1 - a_in) * 26  # 入场上浮
                draw_line(img, parts, H / 2 - 10 + dy, alpha)
                # 强调色横条在字下扫开
                bw = 340 * ease(lt / 0.8)
                d.rounded_rectangle([(W - bw) / 2, H / 2 + 52, (W + bw) / 2, H / 2 + 58],
                                    radius=3, fill=parts[1][1] + (int(255 * alpha),))
    else:
        lt = t - 7.8
        a = ease(lt / 0.6)
        draw_line(img, END_TITLE, H / 2 - 20, a, size=84)
        d.text((W / 2, H / 2 + 70), END_SUB, font=font(30, regular=True),
               fill=(200, 198, 190, int(255 * ease((lt - 0.5) / 0.6))), anchor="mm")
        d.text((W / 2, H / 2 + 125), END_TAG, font=font(26, regular=True),
               fill=(150, 148, 140, int(255 * ease((lt - 0.9) / 0.6))), anchor="mm")
    return img

def audio(path):
    """合成简单配乐：和弦垫 + 节拍点低频脉冲。没现成曲子时先把节奏立住。"""
    sr = 44100; n = int(sr * DUR); t = np.arange(n) / sr
    y = np.zeros(n)
    chords = [[220, 261.63, 329.63], [174.61, 220, 261.63],
              [261.63, 329.63, 392], [196, 246.94, 293.66]]  # Am F C G，每3秒一个
    for i, ch in enumerate(chords):
        seg = (t >= i * 3) & (t < (i + 1) * 3)
        env = np.minimum(1, np.minimum((t - i * 3) / 0.4, ((i + 1) * 3 - t) / 0.4))
        for fq in ch:
            y[seg] += 0.06 * np.sin(2 * np.pi * fq * t[seg]) * env[seg]
    for bt in (0.05, 2.6, 5.2, 7.8):  # 脉冲对齐切镜点
        idx = (t >= bt) & (t < bt + 0.35)
        y[idx] += 0.22 * np.sin(2 * np.pi * 65 * (t[idx] - bt)) * np.exp(-(t[idx] - bt) * 14)
    y *= np.minimum(1, (DUR - t) / 0.8)
    pcm = (np.clip(y, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out.mp4"
    audio("/tmp/cinetic-example-audio.wav")
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-i", "/tmp/cinetic-example-audio.wav",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
         "-c:a", "aac", "-shortest", out],
        stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for i in range(int(FPS * DUR)):
        proc.stdin.write(frame(i / FPS).tobytes())
    proc.stdin.close(); proc.wait()
    print("done", out)
