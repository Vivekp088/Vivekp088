[← Vivek Patel](https://github.com/Vivekp088) · [Open the project](https://github.com/Vivekp088/f1-race-intelligence)

# When the fastest lap is a poor comparison

The [Melbourne finish](https://vivekp088.github.io/f1-race-intelligence/app/?race=2025%7CAustralia&drivers=NOR%2CVER&lap=57&open=1#moment-heading) gives visitors a starting point. The harder engineering question is how to compare pace when the available laps were driven under different conditions.

## From a lap to a whole race

I started by aligning lap starts. That works for comparing two braking points, but it hides the time a driver lost in the pits. For [Race Studio](https://vivekp088.github.io/f1-race-intelligence/studio.html), I kept a shared clock and recorded crossing times. When timing drops out, the marker disappears until there’s another lap I can place.

The [archive tests](https://github.com/Vivekp088/f1-race-intelligence/blob/main/tests/season_archive.js) check each race against its winner, weather and timing records. For a visual check, I select a pit lap in the heatmap and follow the same driver across the line.

## A repeatable example

I use a synthetic four-lap session in the [race insights tests](https://github.com/Vivekp088/f1-race-intelligence/blob/main/tests/test_race_insights.py). These are deliberately constructed test values, separate from the Melbourne results.

| Lap | Driver AAA | Included in the default pace comparison? |
| --- | ---: | --- |
| 1 | 92 s | Yes |
| 2 | 91 s | No. A yellow flag was recorded on this lap. |
| 3 | 130 s | No. This lap exceeds 115% of the driver’s median lap time. |
| 4 | 92 s | Yes |

The raw four-lap mean is **101.25 seconds**. The filtered median is **92 seconds across two laps**. With a sample this small, the count is just as important as the summary. The test also checks that disabling the flag exclusion restores lap two.

## Keeping estimates honest

A change in tyre stint suggests a stop. Without a stop record, the race story labels that transition as inferred. Another test checks that a green flag does not exclude a valid lap. These distinctions matter when a fan tries to explain why two drivers finished seconds apart.

## Reproduce the checks

From the [configured project](https://github.com/Vivekp088/f1-race-intelligence/blob/main/docs/getting-started.md) root, run the following offline tests.

```sh
python -m unittest discover -s tests -p 'test_race_insights.py' -v
```

[Analysis implementation](https://github.com/Vivekp088/f1-race-intelligence/blob/main/services/race_insights.py) · [Data flow](https://github.com/Vivekp088/f1-race-intelligence/blob/main/docs/data-flow.md) · [Authentication tests](https://github.com/Vivekp088/f1-race-intelligence/blob/main/tests/test_openf1_auth.py)
