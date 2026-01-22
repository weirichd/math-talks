.PHONY: build render present html serve clean

SCENE_FILE ?= slides/intro.py
SCENE_NAME ?= Intro
HTML_OUT   ?= dist/talk.html
DIST_DIR   := $(dir $(HTML_OUT))   # ends with trailing slash, e.g. dist/
PORT       ?= 8000

# Serve the exported HTML (host-side, so you can open in any browser)
serve:
	python3 -m http.server $(PORT) --directory $(DIST_DIR)

DOCKER_RUN = UID=$$(id -u) GID=$$(id -g) docker-compose run --rm

build:
	UID=$$(id -u) GID=$$(id -g) docker-compose build

render:
	$(DOCKER_RUN) manim manim-slides render -q l $(SCENE_FILE) $(SCENE_NAME)

html:
	mkdir -p $$(dirname $(HTML_OUT))
	$(DOCKER_RUN) manim manim-slides convert $(SCENE_NAME) $(HTML_OUT)

clean:
	rm -rf media dist

