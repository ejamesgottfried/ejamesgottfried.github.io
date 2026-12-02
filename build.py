"""Builds index.html from the project list below. Run: python3 build.py"""
import html, os
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
VID_SIZE = {  # width, height of each video file
    "emg-claw.mp4": (720, 1052), "fall-detector.mp4": (720, 704), "fpga-accumulator.mp4": (720, 1280),
    "fpga-clock.mp4": (720, 1280), "fpga-piano.mp4": (720, 1280), "fpga-safelock.mp4": (720, 1280), "pedometer.mp4": (720, 870), "uv-meter.mp4": (720, 1280),
}

def ratio(name):
    if name.endswith(".mp4"):
        w, h = VID_SIZE[name]
    else:
        w, h = Image.open(os.path.join(ROOT, "media", name)).size
    return w / h

def V(name, cap, alt, sound=False):  # video, poster is the same name as .jpg
    return ("video-sound" if sound else "video", name, cap, alt)

def I(name, cap, alt, kind="photo"):
    return (kind, name, cap, alt)

PROJECTS = [
 dict(id="octa-research", title="Retinal vessel segmentation for Alzheimer’s detection",
      where="Lee Lab, Brown University", when="Feb 2025 to present", layout="wide",
      thumb="octa.jpg", short="Deep learning research on retinal images",
      lead="I study whether segmenting the blood vessels in retinal OCTA (optical coherence tomography angiography) images makes Alzheimer’s disease and mild cognitive impairment easier to detect.",
      parts=[("What I built", ["A classical baseline (adaptive thresholding plus morphology) and a U-Net for vessel segmentation.",
                               "TogUNet, a configurable PyTorch U-Net where skip connections, attention gates, residual shortcuts and squeeze-and-excitation blocks can each be switched on or off, so one codebase tests many architectures."]),
             ("What I found", ["The U-Net beat the classical baseline by a wide margin: Dice 0.774 vs 0.641 on raw images.",
                               "A 50-run ablation (5 variants, 2 preprocessing conditions, 5-fold cross-validation) on Brown’s HPC cluster showed residual connections were the only addition that helped, by about 0.6 Dice points. Attention and SE did not.",
                               "I presented the work as a poster."])],
      tools="Python, PyTorch, SLURM, Docker",
      rows=[(220, [I("leelab-segmentation.jpg", "Input OCTA image, ground truth, classical result and U-Net result.", "Four panels: input OCTA image, ground truth vessels, classical segmentation, U-Net segmentation", "fig")]),
            (330, [I("leelab-architecture.jpg", "TogUNet architecture. The dots and diamonds mark the optional residual, SE and attention blocks.", "U-Net diagram with optional attention gates and residual and SE blocks", "fig"),
                   I("leelab-results.jpg", "Dice score by method, raw and preprocessed images.", "Bar chart of Dice score for classical, U-Net and four variants", "fig")]),
            (230, [I("leelab-poster.jpg", "Presenting the poster.", "James standing beside his research poster")])]),

 dict(id="fall-detector", title="Wearable impact and fall detector",
      where="Course Developer, Brown School of Engineering", when="July 2026 to present", layout="side",
      thumb="fall.jpg", short="Sensor project for an intro engineering course",
      lead="I’m designing a wearable impact and fall detector as a build project for Brown’s introductory engineering course, so first-year students can wire, program and test a real sensing device.",
      parts=[("What I did", ["Selected the sensors and wrote the embedded C/C++ for sensor acquisition, processing and output.",
                             "Wrote firmware that detects when the sensor freezes after a hard impact and restarts it, so the device keeps working after the event it is meant to catch.",
                             "Writing the documentation that walks students through assembly, wiring, programming, testing and troubleshooting."])],
      tools="Embedded C/C++, microcontrollers",
      rows=[(440, [V("fall-detector.mp4", "Impact test on the breadboard prototype.", "Hands striking and shaking the breadboard prototype")])]),

 dict(id="emg-claw", title="EMG-controlled claw", where="Project", when="", layout="side",
      thumb="emg.jpg", short="A claw driven by forearm muscle signals",
      lead="A 3D-printed robotic claw controlled by my own muscle activity.",
      parts=[("How it works", ["Three surface electrodes on my forearm pick up the EMG (muscle) signal.",
                               "A microcontroller reads the signal and drives a servo that opens and closes the claw."])],
      tools="Arduino, C++, EMG electrodes, servo, 3D printing",
      rows=[(560, [V("emg-claw.mp4", "Flexing my forearm toggles the claw.", "Forearm with electrodes wired to a microcontroller driving a green claw")])]),

 dict(id="fpga", title="FPGA digital design", where="ENGN 1630, Digital Electronics Systems Design", when="Fall 2026", layout="wide",
      thumb="fpga.jpg", short="Four SystemVerilog designs on a DE10 board",
      lead="Four designs written in SystemVerilog and run on an Intel DE10-Standard FPGA board. These were course labs built to assigned specifications.",
      parts=[("Accumulator and clock", ["8-bit signed accumulator with overflow detection and a decimal 7-segment display.",
                                        "1 second clock divided down from the board’s 50 MHz clock."]),
             ("Piano and safe-lock", ["Two-octave piano that scans a 4×4 keypad matrix and divides the 50 MHz clock into square-wave tones.",
                                      "Keypad safe-lock state machine with a shifting 7-segment display, a three-try lockout and an unlock tone."])],
      tools="SystemVerilog, Intel Quartus",
      rows=[(460, [V("fpga-accumulator.mp4", "Accumulator.", "Entering values on the board and reading the sum on the 7-segment display"),
                   V("fpga-clock.mp4", "1 second clock.", "The board counting seconds on the 7-segment display"),
                   V("fpga-piano.mp4", "Keypad piano (sound on).", "Playing notes on the 4x4 keypad wired to the FPGA and a speaker", True),
                   V("fpga-safelock.mp4", "Safe-lock (sound on).", "Entering a code on the keypad while the 7-segment display shifts", True)])]),

 dict(id="optics", title="Optical system design", where="ENGN 1225, Biomedical Optics", when="Fall 2026", layout="wide",
      thumb="optics.jpg", short="An imaging relay and a scanning microscope path",
      lead="Two design labs, both modeled and checked in Python: an imaging relay for a microfluidic channel, and the illumination path of a laser-scanning microscope.",
      parts=[("Telecentric 4f imaging relay", ["Two catalog achromats (Thorlabs AC127-050-A and AC254-075-A) with a 5.5 mm iris as the aperture stop, magnification about −1.5.",
                                               "Checked with ray tracing, a focus sweep and MTF at the center, edge and corner of the field.",
                                               "Met all 12 design requirements. Worst-case MTF was 0.578 against a 0.50 requirement."]),
             ("Scanning microscope illumination", ["Designed the beam expander, scan lens and tube lens relay.",
                                                   "Modeled it with Gaussian-beam propagation and wave-optics focal spot simulation.",
                                                   "Simulated focal spots of about 5 µm FWHM at the center and both ends of the scan, and estimated a 12.6 s volume scan."])],
      tools="Python, Optiland",
      rows=[(250, [I("optics-relay-layout.jpg", "Relay: ray layout.", "Ray diagram of the two-lens relay", "fig"),
                   I("optics-mtf.jpg", "Relay: focus sweep and MTF across the field.", "Focus sweep and MTF curves", "fig")]),
            (300, [I("optics-scan-design.jpg", "Microscope: layout and beam radius along the path.", "Folded layout and Gaussian beam radius plot", "fig"),
                   I("optics-spots.jpg", "Microscope: simulated focal spots across the scan.", "Three simulated focal spots with profiles", "fig")])]),

 dict(id="cubesat", title="CubeSat board assembly and testing", where="Brown Space Engineering", when="Sept 2026 to present", layout="wide",
      thumb="cubesat.jpg", short="Reflow soldering and testing satellite boards",
      lead="I reflow-solder surface-mount components onto boards for the team’s CubeSat and help test the finished boards. Teammates designed the boards; my part is assembly and testing.",
      parts=[("Boards I assembled", ["Burn wire board, electrical power system (EPS) board and compute board."]),
             ("Testing", ["Burn wire test: checked that the board cuts the line.", "Battery testing: checked the pack voltages."])],
      tools="SMD reflow soldering, bench testing",
      rows=[(300, [I("bse-burnwire-board.jpg", "Burn wire board.", "Assembled burn wire board"),
                   I("bse-eps.jpg", "EPS board.", "Assembled electrical power system board"),
                   I("bse-compute.jpg", "Compute board.", "Compute board after reflow"),
                   I("bse-burnwire-test.jpg", "Burn wire test.", "Burn wire board on the bench during a test")]),
            (300, [I("bse-battery-test.jpg", "Battery testing.", "Battery pack under test"),
                   I("bse-cubesat.jpg", "The team’s finished CubeSat.", "Finished CubeSat with solar panels")])]),

 dict(id="pedometer", title="Pedometer", where="Personal project", when="", layout="side",
      thumb="ped.jpg", short="Step counting from an IMU",
      lead="A handheld step counter built around an MPU6050 IMU.",
      parts=[("Step detection", ["Combines all three acceleration axes into one signal.",
                                 "Smooths the signal, then finds peaks and valleys.",
                                 "A dynamic threshold separates real steps from random arm motion."])],
      tools="Arduino, C++, MPU6050",
      rows=[(560, [V("pedometer.mp4", "Walking test with the counter in hand.", "Walking across a room holding the breadboard pedometer")])]),

 dict(id="uv-meter", title="UV index meter", where="Course Developer, Brown School of Engineering", when="", layout="side",
      thumb="uv.jpg", short="A UV sensor add-on for a course project",
      lead="An Arduino prototype that reads a UV sensor and shows the raw reading and UV index on an LCD. I built it as a possible add-on to a soil moisture sensor project for the course I develop.",
      parts=[], tools="Arduino, C++, LCD",
      rows=[(560, [V("uv-meter.mp4", "Reading UV outdoors.", "Holding the breadboard UV meter outside with the LCD showing a reading")])]),

 dict(id="heart-rate", title="Heart rate monitor", where="Project", when="", layout="side",
      thumb="hr.jpg", short="Heart rate and SpO2 from a pulse oximeter",
      lead="A microcontroller reads a MAX30102 pulse oximeter and shows heart rate and blood oxygen (SpO2) on a display.",
      parts=[], tools="Arduino, C++, MAX30102",
      rows=[(560, [I("heart-rate.jpg", "Finger on the MAX30102 sensor.", "Breadboard heart rate monitor with a finger on the sensor")])]),
]

e = html.escape

def media_row(height, items):
    gap = 12
    total = sum(ratio(n) for _, n, _, _ in items)
    maxw = round(total * height + gap * (len(items) - 1))
    out = [f'<div class="row" style="max-width:{maxw}px">']
    for kind, name, cap, alt in items:
        r = ratio(name)
        style = f'flex:{r:.4f} 1 0;'
        if kind.startswith("video"):
            poster = name.replace(".mp4", ".jpg")
            m = (f'<video src="media/{name}" poster="media/{poster}" controls playsinline{"" if kind == "video-sound" else " muted"} preload="metadata" '
                 f'style="aspect-ratio:{r:.4f}" aria-label="{e(alt)}"></video>')
        else:
            cls = ' class="fig"' if kind == "fig" else ""
            m = f'<img{cls} src="media/{name}" alt="{e(alt)}" loading="lazy" style="aspect-ratio:{r:.4f}">'
        out.append(f'<figure style="{style}">{m}<figcaption>{e(cap)}</figcaption></figure>')
    out.append("</div>")
    return "\n".join(out)

def project(p):
    meta = e(p["where"]) + (f'<br>{e(p["when"])}' if p["when"] else "")
    parts = "".join(f'<h3>{e(h)}</h3><ul>' + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul>" for h, xs in p["parts"])
    text = (f'<p class="lead">{e(p["lead"])}</p>{parts}'
            f'<p class="tools">Tools: {e(p["tools"])}</p>')
    rows = "\n".join(media_row(h, items) for h, items in p["rows"])
    return f'''<section class="project {p["layout"]}" id="{p["id"]}">
<header class="phead"><h2>{e(p["title"])}</h2><p class="meta">{meta}</p></header>
<div class="pbody"><div class="ptext">{text}</div><div class="pmedia">{rows}</div></div>
</section>'''

def tile(p):
    return (f'<a class="tile" href="#{p["id"]}"><img src="media/thumbs/{p["thumb"]}" alt="" loading="lazy">'
            f'<span class="tname">{e(p["title"])}</span><span class="tshort">{e(p["short"])}</span></a>')

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>James Gottfried, engineering portfolio</title>
<meta name="description" content="Projects by Edward James Gottfried, Computer Engineering at Brown University: embedded systems, sensors, FPGA design, optics and deep learning research.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top">
<h1>James Gottfried</h1>
<p class="intro">Computer engineering student at Brown University, class of 2028. I build sensors, embedded systems and hardware, mostly for health and the human body. Here is what I have made, with the most substantial work first.</p>
<p class="contact"><a href="mailto:edward_gottfried@brown.edu">edward_gottfried@brown.edu</a><a href="https://github.com/ejamesgottfried">GitHub</a><a href="https://www.linkedin.com/in/e-j-gottfried">LinkedIn</a></p>
</header>
<nav class="sheet" aria-label="Projects">
{"".join(tile(p) for p in PROJECTS)}
</nav>
<main>
{"".join(project(p) for p in PROJECTS)}
<section class="project now" id="now">
<header class="phead"><h2>Also working on</h2></header>
<div class="pbody"><div class="ptext"><p class="lead">I’m on the compute team of Brown Open Silicon’s 8-bit-quant chip, a ternary AI accelerator targeting the GF180 process. I joined in September 2026 and am learning the design.</p></div></div>
</section>
</main>
<footer><p>Edward James Gottfried, Brown University</p><p class="contact"><a href="mailto:edward_gottfried@brown.edu">edward_gottfried@brown.edu</a><a href="https://github.com/ejamesgottfried">GitHub</a><a href="https://www.linkedin.com/in/e-j-gottfried">LinkedIn</a></p></footer>
</body>
</html>
'''
open(os.path.join(ROOT, "index.html"), "w").write(page)
print("wrote index.html")
