# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: MIT OR Apache-2.0
FROM ubuntu:26.04@sha256:a8417def3fc37c2d8cf513fe69ef871d415a45a27847779fae461c5047710edd
RUN apt-get update -qq \
    && apt-get install -y --no-install-recommends \
        build-essential ca-certificates git make python3 rustup
USER ubuntu
ENV PATH=/home/ubuntu/.cargo/bin:$PATH
RUN rustup toolchain install stable --profile minimal \
    && cargo install --locked --version 0.0.77 ssg
