# Why did one disk report pass and the other fail?

I used the same numbers in two checks. With 150 bytes free out of 1,000, the default check said OK. The other one asked for a review. The disk hadn’t changed.

You can reproduce it in PowerShell 7.2 or later with the [DeskChecks module](https://github.com/Vivekp088/it-automation-toolkit/releases/tag/v2.2.0). Extract the ZIP and run these commands from the folder containing DeskChecks.

```powershell
Import-Module ./DeskChecks/DeskChecks.psd1
$disk = @{ TotalBytes = 1000; FreeBytes = 150 }
Get-VolumeAssessment @disk
Get-VolumeAssessment @disk -WarningPercent 20
```

| Free space | Warning threshold | Result |
| --- | --- | --- |
| 15% | 15% | OK |
| 15% | 20% | Review |

The [comparison](https://github.com/Vivekp088/it-automation-toolkit/blob/v2.2.0/Support.psm1) uses `-lt`. At exactly 15%, the first check passes. Change `FreeBytes` to 149 and both checks flag it.

There’s a catch when you’re looking at a real ticket. Try `TotalBytes = 1000000` and `FreeBytes = 149999`. The report displays 15.000% after rounding, but the actual value is 14.9999%. The default check correctly flags it.

I’d put the free and total byte counts, volume, capture time and policy threshold in the ticket. That gives the next person enough to repeat the comparison without guessing which rule ran.
