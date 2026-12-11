"""Regenerates docs/screenshots/*.png from the real UI.

    python tools/screenshots.py [capture1.jxl capture2.jxr ...]

Opens UltraShot with the given captures (default: the files in examples/), drives the page through
pywebview and grabs the window with PrintWindow, so the images match what users see. Nothing is
saved to the real settings and no watch folder / startup integration is touched.
"""
import ctypes
import os
import sys
import threading
import time
from ctypes import wintypes

from PIL import Image
import webview

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import ultrashot as U  # noqa: E402

OUT = os.environ.get("SHOT_OUT") or os.path.join(ROOT, "docs", "screenshots")
W, H = int(os.environ.get("SHOT_W", 1280)), int(os.environ.get("SHOT_H", 840))   # SHOT_W=1920 SHOT_H=1080 for Store listings
VIDEO = os.environ.get("SHOT_VIDEO", "")   # an HDR recording for the video editor screenshot; skipped when unset


def grab_window(title, path):
    user32, gdi32 = ctypes.windll.user32, ctypes.windll.gdi32
    hwnd = user32.FindWindowW(None, title)
    if not hwnd:
        raise RuntimeError(f"window '{title}' not found")
    rect = wintypes.RECT()
    user32.GetWindowRect(hwnd, ctypes.byref(rect))
    w, h = rect.right - rect.left, rect.bottom - rect.top
    hdc = user32.GetWindowDC(hwnd)
    mem = gdi32.CreateCompatibleDC(hdc)
    bmp = gdi32.CreateCompatibleBitmap(hdc, w, h)
    gdi32.SelectObject(mem, bmp)
    user32.PrintWindow(hwnd, mem, 2)  # PW_RENDERFULLCONTENT: works for WebView2, even if covered

    class BMI(ctypes.Structure):
        _fields_ = [("biSize", wintypes.DWORD), ("biWidth", wintypes.LONG), ("biHeight", wintypes.LONG),
                    ("biPlanes", wintypes.WORD), ("biBitCount", wintypes.WORD), ("biCompression", wintypes.DWORD),
                    ("biSizeImage", wintypes.DWORD), ("biXPelsPerMeter", wintypes.LONG),
                    ("biYPelsPerMeter", wintypes.LONG), ("biClrUsed", wintypes.DWORD), ("biClrImportant", wintypes.DWORD)]
    bmi = BMI(ctypes.sizeof(BMI), w, -h, 1, 32, 0, 0, 0, 0, 0, 0)
    buf = ctypes.create_string_buffer(w * h * 4)
    gdi32.GetDIBits(mem, bmp, 0, h, buf, ctypes.byref(bmi), 0)
    img = Image.frombuffer("RGBA", (w, h), buf.raw, "raw", "BGRA", 0, 1).convert("RGB")
    gdi32.DeleteObject(bmp)
    gdi32.DeleteDC(mem)
    user32.ReleaseDC(hwnd, hdc)
    img.save(path)
    print("saved", path, img.size)



def video_scene(app, api, js, shot, video, width_px):
    """The video editor on a real recording: two segments joined with the part between them sped
    through, the 9:16 frame with its window on the player, and a finished export with its report.
    Skipped without a file."""
    if not video or not os.path.exists(video):
        print("no recording given (SHOT_VIDEO), skipping the video editor screenshot")
        return
    import tempfile as _tf
    js("VideoUI.open()")
    ids = app.video.add_paths([video])
    if not ids:
        return
    t = time.time()
    while time.time() - t < 120 and app.video.videos[ids[0]]["status"] == "probing":
        time.sleep(0.3)
    time.sleep(4.0)
    info = app.video.videos[ids[0]]["info"]
    d = info["duration"]
    a, seg, gap = min(12.0, d * 0.1), min(2.5, d * 0.22), min(4.0, d * 0.35)
    for start in (a, a + seg + gap):
        js(f"vPlayer.currentTime = {start:.3f}; document.querySelector('#vSetIn').click()"); time.sleep(1.5)
        js(f"vPlayer.currentTime = {start + seg:.3f}; document.querySelector('#vSetOut').click()"); time.sleep(0.6)
        js("document.querySelector('#vAddSeg').click()"); time.sleep(0.5)
    js("if (!document.querySelector('#vJoin').classList.contains('on')) document.querySelector('#vJoin').click()"); time.sleep(0.4)
    js("document.querySelector('#vGaps button[data-v=\"speed\"]').click()"); time.sleep(0.4)
    js("document.querySelector('#vFrame button[data-v=\"9:16\"]').click()"); time.sleep(0.8)
    js("""(()=>{ const w=document.querySelector('#vCropWin'); const r=w.getBoundingClientRect(); const cx=r.left+r.width/2, cy=r.top+r.height/2;
      const ev=(type,x,y)=>w.dispatchEvent(new PointerEvent(type,{bubbles:true,cancelable:true,clientX:x,clientY:y,button:0,pointerId:1,isPrimary:true}));
      ev('pointerdown',cx,cy); ev('pointermove',cx-%d,cy); ev('pointerup',cx-%d,cy); })()""" % (width_px, width_px)); time.sleep(0.5)
    out_dir = _tf.mkdtemp(prefix="ultrashot-shots-video-")
    orig = api.video_export
    api.video_export = lambda segments, join=False, out_dir_=None, name="", frame=None, gaps=None: orig(segments, join, out_dir, name, frame, gaps)
    js("document.querySelector('#vExport').click()")
    t = time.time()
    while time.time() - t < 600 and (not app.video.job or app.video.job.get("running")):
        time.sleep(0.5)
    api.video_export = orig
    time.sleep(2.5)
    js(f"vPlayer.currentTime = {a + 1.5:.3f}"); time.sleep(1.5)
    shot("video-editor.png")


def main():
    files = [a for a in sys.argv[1:] if os.path.exists(a)]
    if not files:
        ex = os.path.join(ROOT, "examples")
        files = [os.path.join(ex, f) for f in sorted(os.listdir(ex)) if f.lower().endswith(U.EXTS)]
    os.makedirs(OUT, exist_ok=True)
    ctypes.windll.shcore.SetProcessDpiAwareness(1)

    # Keep the demo run away from the real app's remembered list and thumbnail cache.
    import tempfile
    scratch = tempfile.mkdtemp(prefix="ultrashot-shots-")
    U.SESSION_FILE = os.path.join(scratch, "session.json")
    U.THUMB_DIR = os.path.join(scratch, "thumbs")
    app = U.App()
    app.settings.update(watch=False, startup=False, explorer_menu=False, tray=False, theme="dark",
                        ig_crop="4:5", exposure=0.0, knee=0.6, auto_sdr=False,
                        pane_order=[], pane_widths={}, tile_sort="added_desc")
    U.save_settings = lambda s: None            # never persist the demo settings
    app.apply_integrations = lambda: None
    api = U.Api(app)
    title = U.APP_NAME + " "   # trailing space: never confused with an UltraShot already running
    window = webview.create_window(title, os.path.join(U.UI_DIR, "index.html"), js_api=api,
                                   width=W, height=H, background_color="#0e1014", text_select=False)
    app.window = window

    def js(code):
        window.evaluate_js(code)

    def shot(name):
        grab_window(title, os.path.join(OUT, name))

    def flow():
        time.sleep(2.0)
        app.add_paths(files)
        t = time.time()
        while time.time() - t < 120 and any(f["thumb"] is None and f["status"] != "failed" for f in app.files.values()):
            time.sleep(0.3)
        time.sleep(1.0)
        shot("main.png")
        js("document.querySelector('.card').click()")
        time.sleep(3.0)
        shot("inspector.png")
        js("document.querySelector('#inspTarget button[data-v=ig]').click()")
        time.sleep(3.0)
        shot("instagram-crop.png")
        js("document.querySelector('#inspTarget button[data-v=heat]').click()")
        time.sleep(3.0)
        shot("highlights-map.png")
        js("closeInspector(); document.querySelector('#chipLook').click()")
        time.sleep(0.8)
        shot("sdr-look-menu.png")
        js("document.querySelector('#popover').classList.add('hidden'); openSettings()")
        time.sleep(1.0)
        shot("settings.png")
        js("closeSettings(); openLog()")
        time.sleep(1.0)
        shot("log.png")
        js("openSettings(); document.querySelector('.card').click()")
        time.sleep(3.0)
        shot("panes-side-by-side.png")
        # Convert the first capture into a scratch folder, then show the viewer's compare and details.
        import tempfile
        scratch = tempfile.mkdtemp(prefix="ultrashot-shots-")
        app.settings.update(save_mode="folder", save_dir=scratch, overwrite=True, ig_crop="none")
        fid = next(iter(app.files))
        app.convert([fid])
        t = time.time()
        while time.time() - t < 240 and app.files[fid]["status"] in ("queued", "working"):
            time.sleep(0.5)
        js(f"closeSettings(); closeInspector(); openLightbox('{fid}')")
        time.sleep(3.0)
        js("document.querySelector('#lbWhich button[data-v=full]').click()")
        time.sleep(3.0)
        js("document.querySelector('#lbCompareBtn').click(); LB.cmpMode='source'; loadCompare()")
        time.sleep(16.0)
        js("setWipe(55)")
        time.sleep(0.5)
        shot("compare.png")
        js("setCompare(false); document.querySelector('#lbInfo').click()")
        time.sleep(6.0)
        shot("file-details.png")
        js("closeLightbox()"); time.sleep(0.8)
        video_scene(app, api, js, shot, VIDEO, 160)
        window.destroy()

    window.events.loaded += lambda: threading.Thread(target=flow, daemon=True).start()
    webview.start(private_mode=True)


if __name__ == "__main__":
    main()
