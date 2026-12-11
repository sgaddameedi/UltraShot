# UltraShot: Microsoft Store listing

Everything below is ready to paste into Partner Center, section by section, in the order the
submission presents them. Image files are in `packaging\msix\store-listing\` after running
`python packaging/msix/make_store_images.py` and the screenshot command from `docs/store.md`.

## Pricing and availability

- Base price: **Free**
- Markets: **All markets**
- Discoverability: **Make this product available and discoverable in the Store**
- Schedule: publish as soon as it passes certification

## Properties

- Category: **Photo & video**
- Subcategory: leave empty
- Privacy policy URL: `https://github.com/sgaddameedi/UltraShot/blob/main/docs/privacy.md`
- Website: `https://sgaddameedi.github.io/UltraShot/`
- Support contact info: `https://github.com/sgaddameedi/UltraShot/issues`
- Game settings, display mode, accessibility: leave unchecked
- System requirements, minimum: OS **Windows 10 version 1809 (build 17763) or later**, architecture **x64**, memory **2 GB**, DirectX **not required**, video memory **not required**
- System requirements, recommended: memory **8 GB**, and add a note that an HDR display is needed to see the HDR result in the built-in viewer (the conversion itself works on any display)

## Age ratings

Answer **No** to every question in the IARC questionnaire (no violence, no user interaction, no
sharing of personal information, no purchases, no location). The result is an all-ages rating.

## Packages

- Upload `dist\UltraShot.msix`
- Device family availability: tick **Windows 10/11 desktop** only
- The *runFullTrust* warning is expected; its justification goes under Submission options

## Store listing, English (United States)

### Description

UltraShot turns HDR game screenshots into pictures you can actually share. Games running in HDR produce captures that look spectacular on the display they were taken on and then fall apart the moment they leave it: ReShade writes JPEG XL files, the NVIDIA App and the Windows Game Bar write JPEG XR, and neither format is understood by Instagram, Threads, Google Photos, messaging apps or most browsers. The usual fix is to convert to an ordinary JPEG, which throws the HDR away and leaves a flat, washed-out image of a moment that was anything but.

UltraShot converts those captures into Ultra HDR JPEGs. An Ultra HDR file is a normal JPEG with a gain map embedded in it, the format Android, Chrome, Edge and Instagram already support. A screen without HDR shows a carefully tone-mapped SDR image, and an HDR screen reconstructs the full brightness of the original capture, highlight for highlight. The file is a single .jpg, it uploads anywhere a JPEG uploads, and Instagram keeps the HDR layer intact instead of flattening it.

The HDR data is never altered. UltraShot reads the capture at its full precision, measures its real peak brightness and writes gain-map metadata that matches it exactly, so phones apply the complete HDR layer rather than a fraction of it. You control the SDR side with a live preview: exposure and a highlight knee shape how the picture looks on ordinary screens, a highlights map shows where the HDR lives, and an Instagram-sized copy with a chosen crop is produced alongside the full-resolution file so nothing has to change at upload time.

The Video tab does the same for HDR recordings. Clips from the NVIDIA App, OBS, the Windows Game Bar, a capture card or a phone are trimmed, split and joined without re-encoding a frame: cuts land on keyframes, the packets are copied as recorded, and every export is read back and compared with its source so the codec, the 10-bit samples, the colour tags, the mastering display and content light metadata and the audio are known to have survived. Recordings stream straight from disk, so a fifty-gigabyte file opens at once. A frame choice reframes a piece for Shorts, Reels and feed posts, 9:16, 4:5, 1:1 or 16:9, with the window dragged on the player; that one export is encoded again on the GPU at near-lossless quality with the HDR carried across, and the editor says so plainly. Joined segments can keep what lies between them at 4 to 32 times speed, so a long session becomes one continuous run in which the moments you marked play at normal speed and everything else hurries past, picture and sound together.

A watch folder converts new captures automatically as you play, the app lives in the system tray and can start with Windows, and the built-in viewer shows the finished files in HDR on an HDR display. Compare lets you wipe between the SDR base and the HDR rendering, or between the original capture and the finished file at actual pixels, with measured error figures, so you can see for yourself that nothing was lost. A details panel reads the finished JPEG back from disk and lists everything it contains, from chroma subsampling and the colour profile to the gain-map metadata and the peak brightness a phone will reconstruct.

UltraShot runs entirely on your PC. It makes no network connections, collects no data and needs no account. It is free and open source under the MIT licence; the code, documentation and a gallery of 4K HDR examples are at github.com/sgaddameedi/UltraShot.

Supported input: JPEG XL (.jxl) from ReShade, including scRGB float and PQ 16-bit captures; JPEG XR (.jxr) from the NVIDIA App and the Windows Game Bar. Output: Ultra HDR JPEG with an ISO 21496-1 and Adobe gain map, quality 100, 4:4:4 chroma. Recordings: MP4, MKV, MOV, M2TS and WebM in HEVC, AV1 or H.264, HDR10, HLG, Dolby Vision or SDR; exports keep the recording's own codec, and reframed exports use AV1 or HEVC.

### What's new in this version

UltraShot 1.4 speeds through the parts between your segments. Mark the moments of a recording that matter, choose Speed through between them at 4, 8, 16 or 32 times, and the export is one continuous run in which your segments play at normal speed and everything else hurries past, with the sound kept at its own pitch and the HDR carried across; chips between the segments show each gap and how long it will take, and the progress bar walks through the pieces. Encoded exports, reframes included, are two and a half times faster than in 1.3 at the same measured quality. Version 1.3 added the Video tab itself: lossless trims, splits and joins of HDR recordings, every export read back and checked, and a frame choice for Shorts, Reels and feed posts.

### Product features

One per line, each under 200 characters:

- Converts ReShade JPEG XL and NVIDIA App / Game Bar JPEG XR HDR screenshots into Ultra HDR JPEGs
- Output stays HDR on Instagram, Threads, Google Photos, Chrome, Edge and Android phones
- The HDR data is never altered; the gain map is matched to the capture's real peak brightness
- Live preview of the SDR base image with exposure and highlight-knee controls
- Highlights map shows which pixels exceed SDR white and which exceed 1000 nits
- Instagram-ready copy with 4:5, 1:1, 16:9, 9:16 or 1.91:1 crop and adjustable framing
- Watch folder converts new captures automatically while you play
- Built-in viewer shows results in HDR, with a wipe between SDR and HDR or source and output
- File details panel reads the finished JPEG back and lists every tag and the gain-map metadata
- Trims, splits and joins HDR recordings on keyframes without re-encoding, every export verified against its source
- Reframes a piece 9:16, 4:5, 1:1 or 16:9 for Shorts, Reels and feeds, encoded on the GPU with the HDR carried across
- Speeds through the parts between segments at 4 to 32×, so a long session becomes one run with the marked moments at normal speed
- Runs from the system tray and can start with Windows
- Works entirely offline, collects no data, needs no account
- Free and open source under the MIT licence

### Screenshots

Desktop, 3840×2160, from `packaging\msix\store-listing\slides\`, produced by
`python tools/store_slides.py`. Each slide shows one feature large on a frameless capture of the
app running on the 4K gallery pictures, with its own headline, so the Store page reads as a tour
rather than a row of small windows. Upload in this order; the caption field can stay empty since
the headline is in the picture, or carry the short line given here:

1. `01-drop.png`: Drop ReShade and NVIDIA / Game Bar captures, or let the watch folder pick them up
2. `02-viewer.png`: The built-in viewer shows the finished files in real HDR on an HDR display
3. `03-compare.png`: Wipe between what SDR screens see and what HDR screens see
4. `04-polish.png`: Warmth, contrast, vibrance, shadows and a watermark, with the HDR left intact
5. `05-frame.png`: Frame the Instagram copy by dragging the picture inside the crop window
6. `06-details.png`: Every tag in the finished JPEG, read back from the file
7. `07-highlights.png`: The highlights map shows where the HDR lives
8. `08-settings.png`: Watch folder, tray, start with Windows and the output settings
9. `09-video.png`: Cut and join HDR recordings losslessly, speed through the parts between, and frame them for Shorts and Reels

The video slide needs a real recording: set `SHOT_VIDEO` to an HDR recording before running
`tools/store_slides.py`, otherwise that slide is skipped.

### Trailer

`python tools/store_trailer.py` (after `tools/store_slides.py`) writes `trailer.mp4` and
`trailer-thumbnail.png` into `packaging\msix\store-listing\`. Partner Center accepts trailers at exactly 1920×1080, so `trailer.mp4` is 57 seconds of 1080p
H.264 at 30 frames per second with a silent stereo track, downscaled with a Lanczos filter from the
4K render kept beside it as `trailer-4k-master.mp4`, which is what Partner Center accepts,
and it is built from the real app recorded with the interface at a device scale of 2, so the 4K
frames are native detail, with a camera that eases into
the inspector while the Polish sliders move, into the crop window while the Instagram frame is
dragged, across the grid while every capture converts, into the compare metrics, the file details
and the settings page, and an end card with the website. Under *Trailers and
additional assets* upload the video, give it the title `UltraShot in a minute`, and upload the
thumbnail. The 16:9 super hero art above must be in place for the trailer to show at the top of
the listing.

### Store logos and additional art

All from `packaging\msix\store-listing\`, one file for every slot Partner Center offers. The three
tile icons and the 16:9 image matter most: the tile icons are what Windows shows in the Store
app and the Start menu, and the 16:9 image is the large header on the product page.

| Partner Center slot | Size | File |
| --- | --- | --- |
| App tile icon 1:1 | 300×300 | `store-logo-300x300.png` |
| App tile icon 1:1 | 150×150 | `store-logo-150x150.png` |
| App tile icon 1:1 | 71×71 | `store-logo-71x71.png` |
| Box art 1:1 | 1080×1080 | `store-box-1080x1080.png` |
| Poster art 2:3 | 720×1080 | `store-poster-720x1080.png` |
| Poster art 9:16 | 1080×1920 | `store-poster-1080x1920.png` |
| Super hero art 16:9 (4K) | 3840×2160 | `store-hero-3840x2160.png` |
| Super hero art 16:9 (HD), if 4K is refused | 1920×1080 | `store-banner-1920x1080.png` |
| Promotional art 2:1 | 2400×1200 | `store-poster-2400x1200.png` |

Partner Center accepts either size where it lists two; upload the 4K hero art, which the Store
scales down for smaller placements. Slots the dashboard does not show can be ignored.

### Additional information

- Short title: `UltraShot`
- Sort title: `UltraShot`
- Voice title: `Ultra Shot`
- Short description. The Store shows only the first line or two of this field on tiles and in search
  results, so the core function must come first and each version must read as a complete thought.
  Primary, 208 characters:

  > Turns HDR game screenshots from ReShade, the NVIDIA App and Game Bar into Ultra HDR JPEGs that stay HDR on Instagram, Google Photos, Chrome and phones, and cuts HDR recordings losslessly for Shorts and Reels.

  If that is clipped where you look at it, 154 characters:

  > Converts HDR game screenshots into Ultra HDR JPEGs that stay HDR on Instagram, Chrome and phones, and cuts HDR recordings losslessly for Shorts and Reels.

  And for a single tile line, 87 characters:

  > Ultra HDR JPEGs from HDR screenshots, and lossless HDR video cuts for Shorts and Reels.

- Search terms (up to seven, each under 30 characters): `HDR screenshot`, `Ultra HDR`, `gain map`, `Instagram HDR`, `ReShade JXL`, `HDR video trim`, `Shorts HDR`
- Copyright and trademark info: `© 2026 Sharath Gaddameedi. Released under the MIT licence.`
- Additional licence terms: `MIT licence: https://github.com/sgaddameedi/UltraShot/blob/main/LICENSE`
- Developed by: `Sharath Gaddameedi`

## Submission options

- Publishing hold options: **Publish this submission as soon as it passes certification**
- Restricted capabilities justification (runFullTrust):

  > UltraShot is a packaged Win32 desktop application (Python runtime with a WebView2 window). Full trust is required to run the native image codecs, read the user's screenshot folder that the app watches, write converted files next to the originals, and place an icon in the system tray. The app makes no network connections and collects no data.

- Notes for certification:

  > No account or sign-in is needed. To test a conversion, download the sample HDR capture at https://github.com/sgaddameedi/UltraShot/raw/main/examples/sample-hdr10.jxl and drop it on the window; the converted JPEG appears in a "4K HDR" folder next to the original and an Instagram copy in "Insta". The watch folder defaults to Videos\Captures and only reacts to files created after the app starts. An HDR display is required only to see the HDR result in the built-in viewer; the conversion works on any display.
