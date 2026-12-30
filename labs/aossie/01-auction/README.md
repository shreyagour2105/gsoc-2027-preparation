# AOSSIE — Curve auction

**Prototype** · [Prototype PDF](prototype.pdf)

**Requested:** Derive intersection times for declining bids and rising asks, automate matching and settle orders through a contract, keeper and web client.

**Here:** An exact rational crossing for two linear orders, including partial fills and expiration.

**Not covered:** No order-book concurrency, blockchain, wallet or settlement.

**Upstream context:** No specific implementation repository verified.; [StabilityNexus/Windmill-EVM-Contracts](https://github.com/StabilityNexus/Windmill-EVM-Contracts) (reference only; repository and license not verified). No upstream code or assets included.

## Run from the repository root

```sh
python3 labs/run.py 01
python3 labs/aossie/01-auction/test_project.py
```

Use a local JSON file as the second argument to the runner. See [EXAMPLE](project.py) for its shape and [tests](test_project.py) for edge cases.

## Source credit

The [2026 proposal (external reference)](https://github.com/satwiksps/GSoC_archive_2026/blob/5e6a08818a7ff4dfbf9215e86683b5a6a64c676f/AOSSIE/Accepted/Order-Book%20Auction-Based%20Exchange_aniket866.pdf) is the original applicant’s work, not this learning exercise. The linked source is not bundled here.
