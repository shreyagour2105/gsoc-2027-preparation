# stdlib — Batch ML

**Prototype** · [Proposal PDF](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/stdlib/Accepted/Add%20Batch%20Machine%20Learning%20Algorithms%20in%20Javascript%20and%20C_nakul-krishnakumar.pdf) (26 pages)

**Requested:** Develop batch machine learning components including strided trainers, Lloyd clustering and JavaScript and C APIs.

**Here:** One-dimensional Lloyd clustering in Python and JavaScript, plus a C update kernel.

**Not covered:** No multidimensional model, SGD, package distribution or bindings.

**Upstream context:** [stdlib-js/stdlib](https://github.com/stdlib-js/stdlib) (repository; Apache-2.0). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 39
python3 labs/stdlib/39-batch-kmeans/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

Additional commands are in the [lab guide](../../README.md).
