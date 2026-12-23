# beonux.github.io · verification notes

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Desktop tour | 3840 × 2160 GIF | Six views of Beonux Shell |

Run `make check` and inspect the generated home page, press page, sitemap and robots file. The [desktop recording notes](https://github.com/beonux/beonux-shell/tree/feat/v0.0.1/docs/DEMO.md) describe the capture. Check resolution with `magick identify` on the downloaded GIF. It measures image dimensions, not interactive frame rate.

Record the commit with `git rev-parse HEAD`, the environment and the complete output. A successful source check cannot establish desktop speed, hardware compatibility or recovery after a power loss.
