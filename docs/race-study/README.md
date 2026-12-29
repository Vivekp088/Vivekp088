# Race Intelligence

[Open the demo](https://vivekp088.github.io/f1-race-intelligence/) · [Source revision](https://github.com/Vivekp088/f1-race-intelligence/tree/89a2bb467d4f7f396e54f79af0bd27ff21b3f1e2) · [Verification file](https://github.com/Vivekp088/f1-race-intelligence/blob/89a2bb467d4f7f396e54f79af0bd27ff21b3f1e2/README.md)

## Where did one driver gain time relative to another?

The interface connects timing gaps to location and strategy. Comparing a lap in context helps distinguish changes in pace from differences in tyre age.

![Race Intelligence application, captured on 28 December 2026](screen.jpg)

## How it works

```mermaid
flowchart LR
  N0["Timing and telemetry"] --> N1["Session processing"] --> N2["Lap comparison"] --> N3["Race Studio"]
```

## Reproduce the observation

Open Race Studio, choose two drivers and compare a lap with the surrounding stint. Inspect braking and acceleration before drawing a conclusion.

Look for a repeatable change in the time gap at the same location. Exclude traffic, pit laps and missing samples from the comparison.

## Scope and limitations

Telemetry alone cannot establish driver intent, exact fuel load or the cause of a strategy call.

The screenshot records the public demo on 28 December 2026. The linked checks cover the source revision. The hosted demo may change independently.

## Build evidence

- [Cross-platform Python checks](https://github.com/Vivekp088/f1-race-intelligence/actions/runs/52359498827) · success
- [Publish project website](https://github.com/Vivekp088/f1-race-intelligence/actions/runs/52359498937) · success
