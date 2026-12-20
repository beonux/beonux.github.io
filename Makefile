.PHONY: build check preview clean

build:
	@ssg build -f ssg.toml
	@mkdir -p public/images
	@cp -a images/. public/images/

check: build
	@python3 scripts/check-readme.py
	@test -f public/index.html
	@test -f public/press/index.html
	@test -f public/sitemap.xml
	@test -f public/robots.txt
	@echo "[check] beonux.github.io checks passed."

preview: build
	@xdg-open public/index.html >/dev/null 2>&1 &

clean:
	@rm -rf public
