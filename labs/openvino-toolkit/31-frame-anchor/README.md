# OpenVINO Toolkit — Frame conditioning

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Add image conditioning to the LTX video pipeline, keep frame zero fixed, expose C++ and Python APIs and benchmark results.

**Here:** Toy frame blending with an unchanged first frame and dimension validation.

**Not covered:** No trained pipeline, actual video, model weights or benchmarks.

**Upstream context:** [openvinotoolkit/openvino.genai](https://github.com/openvinotoolkit/openvino.genai) (repository; Apache-2.0). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 31
python3 labs/openvino-toolkit/31-frame-anchor/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/OpenVINO%20Toolkit/Accepted/OpenVINO%20GenAI%20Image-to-Video_goyaladitya05.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
