# Engineering notes

[Activity report](engineering-dashboard.md) · [Project architecture](case-studies.md#architecture) · [Portfolio tests](https://github.com/Vivekp088/vivekp088.github.io/actions)

## December 2026 · Window previews without screenshots

In VivekOS, the Notebook can contain a visitor’s troubleshooting notes. Mission Control only needs to show which window is which. I used the positions of headings, buttons and sections to draw a simplified layout. The drawing leaves out the text.

```mermaid
flowchart LR
    A[Open window] --> B[Measure element bounds]
    B --> C[Draw layout on canvas]
    C --> D[Choose a window]
    D --> E[Restore or snap]
```

The first desktop screenshots showed empty tiles even though the tests found both windows. A shared canvas style placed the drawings behind the buttons. I changed the stacking order, added a browser assertion and inspected the new screenshots. A check that counts buttons can pass while the control is still hard to use.

[Implementation](https://github.com/Vivekp088/vivekp088.github.io/pull/35) · [Regression fix](https://github.com/Vivekp088/vivekp088.github.io/commit/920ea2840d3377fe45116bafc6914a0ae8561485) · [Test run](https://github.com/Vivekp088/vivekp088.github.io/actions/runs/52444335042)

## Technology radar

| Stage | Technology | Practical question |
| --- | --- | --- |
| In use | Python and SQLite | Which intake checks should block a sample? [Validation lab](https://github.com/Vivekp088/laboratory-sample-validation) |
| In use | SQL and Power BI | Which tickets belong in the service target calculation? [Service desk](https://github.com/Vivekp088/power-bi-service-desk) |
| Evaluating | Browser performance APIs | How much can a browser measure consistently across devices? [VivekOS](https://github.com/Vivekp088/vivekp088.github.io/pull/35) |

## Weekly checks

Open a completed [workflow run](https://github.com/Vivekp088/Vivekp088/actions/workflows/health.yml) and read its summary. Each row links to the latest sampled default-branch workflow, the release list and open work. A single run only describes that workflow. Missing data is marked unavailable. The report uses public GitHub endpoints and never writes repository content.
