.PHONY: build check preview clean

build: clean
	@cat styles/*.css > _layouts/styles.css
	@ssg build -f ssg.toml
	@mkdir -p public/fonts public/captions
	@cp -a fonts/. public/fonts/
	@cp -a assets/captions/. public/captions/
	@python3 scripts/build-discovery.py
	@python3 scripts/name_tables.py public
	@python3 scripts/download_counts.py public downloads.json
	@python3 scripts/parts_page.py public data/inventory.json
	@python3 scripts/french_spaces.py public

# Every check that needs no browser, for the container and for a quick look.
.PHONY: check-files
check-files: build
	@python3 scripts/check-readme.py
	@python3 scripts/check-name.py
	@python3 scripts/check_names.py
	@python3 -I scripts/check_markdown_links.py --except content
	@python3 -I scripts/check_form.py --except content --except assets --except faq
	@python3 -I scripts/check_snippets.py
	@python3 -I scripts/check_spelling.py
	@python3 -I scripts/check_complexity.py
	@python3 -I scripts/check_js.py
	@python3 -I scripts/make_opening.py check
	@python3 -I scripts/check_versions.py
	@python3 -I scripts/check_dependencies.py
	@python3 scripts/check-diagrams.py
	@python3 scripts/check-claims.py
	@python3 scripts/check_keys.py
	@python3 scripts/check-launch-proof.py
	@python3 scripts/cdn_assets.py check
	@test -f public/index.html
	@python3 -I scripts/check_page_links.py public
	@python3 -I scripts/check_styles.py public
	@test -f public/fr/index.html
	@test -f public/press/index.html
	@test -f public/sitemap.xml
	@test -f public/robots.txt
	@find public -name '*.html' -type f -print | while IFS= read -r page; do \
		grep -q 'href="https://sebastienrousseau.com/" rel="author">Sebastien Rousseau</a>' "$$page" || { echo "Missing author in $$page"; exit 1; }; \
	done
	@echo "[check] the files are right. make check looks at them in a browser as well."

check: check-files
	@python3 scripts/check-readability-and-layout.py --public public --kept docs/QUALITY-BASELINE.md
	@python3 scripts/check_touch.py public
	@python3 scripts/check_fit.py public
	@python3 scripts/check_weight.py public
	@echo "[check] beonux.github.io checks passed."

# Write the report on every page again, after a change of its words.
.PHONY: quality
quality: build
	@python3 scripts/check-readability-and-layout.py --public public --baseline docs/QUALITY-BASELINE.md

preview: build
	@xdg-open public/index.html >/dev/null 2>&1 &

clean:
	@rm -rf public

.PHONY: bench
bench:
	@python3 scripts/bench.py

.PHONY: coverage
coverage: build
	@python3 scripts/coverage.py
	@python3 scripts/browser_coverage.py

.PHONY: test
test: check
	@python3 -m unittest discover -s tests -v

.PHONY: lean
lean:
	@PATH="$$HOME/.elan/bin:$$PATH" bash -c 'cd proofs && lake build'

.PHONY: telemetry
telemetry:
	@python3 scripts/observability.py

.PHONY: sbom
sbom:
	@python3 scripts/sbom.py --verify

.PHONY: verify-website
verify-website: build lean tools
	@PATH="$(CURDIR)/tools/node_modules/.bin:$$PATH" python3 scripts/verify-website.py

.PHONY: tools
tools:
	@npm ci --prefix tools --ignore-scripts --no-audit --no-fund --silent

.PHONY: lint
lint:
	@ruff check .
	@ruff format --check .

.PHONY: verify-images
verify-images: build
	@python3 scripts/cdn_assets.py verify

.PHONY: planned-images
planned-images: build
	@python3 scripts/cdn_assets.py planned

# Every file of a release, made twice and compared. It sends nothing.
.PHONY: release
release:
	@python3 scripts/release.py try

.PHONY: licences
licences:
	@reuse lint --quiet
