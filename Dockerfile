FROM python:3.11-slim

ENV DEBIAN_FRONTEND=noninteractive \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# System deps: cairo/pango for rendering, ffmpeg for video, texlive for MathTex
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    ffmpeg \
    pkg-config \
    libcairo2-dev \
    libpango1.0-dev \
    dvisvgm \
    latexmk \
    texlive-latex-base \
    texlive-latex-extra \
    texlive-fonts-recommended \
    texlive-science \
    && rm -rf /var/lib/apt/lists/*


# Install Python deps directly (avoid Poetry entirely inside container)
# Pin manim to 0.18.1 to avoid the av>=14 conflict with current manim-slides.
RUN pip install --no-cache-dir \
    "manim==0.18.1" \
    "manim-slides==5.5.3"

WORKDIR /work

