# LibreCube Initiative — Receiver stages

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Build a GNU Radio receiver with filtering, synchronization, demodulation and frame decoding. Diagrams show simulated input and a hardware path.

**Here:** Moving-average filtering and phase differences for synthetic IQ samples.

**Not covered:** No radio hardware, GNU Radio graph, LoRa or packet decoding.

**Upstream context:** No specific implementation repository verified.. No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 19
python3 labs/librecube-initiative/19-iq-filter/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/LibreCube%20Initiative/Accepted/GNU%20Radio%20Based%20SDR%20Reciever_DitoluT.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
