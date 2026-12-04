# Demo 4: automated weekly campaign report

`weekly_report.py` turns raw post data into the Monday-morning email a CMO actually reads:

- spend vs. **budget plan** per channel (*Plan* and *vs plan* columns), plus cumulative pacing to date.
  The plan, `data/budget_plan.csv`, gives each channel a fixed weekly amount: TikTok $1,750, Instagram $1,500,
  YouTube $1,000, LinkedIn $750 ($5,000 a week, $60,000 over 12 weeks)
- trials, CPA, customers, CAC and school demo requests, with week-over-week change
- **alerts**: overspend > 10%, CPA/CAC up > 40% vs the previous 3 weeks, and a **trust signal** when parent or educator conversion drops > 30%
- a **minimum-volume guard**: a startup's weekly numbers are small (often around 10 customers per channel), so rules only fire when there is enough data
- writes `reports/weekly_report_wkNN.md` and `.html`; optionally posts the alerts to Slack (`SLACK_WEBHOOK_URL`)

```bash
python demos/04_automation/weekly_report.py --week 7    # privacy incident: parent conversion down 45%
python demos/04_automation/weekly_report.py --week 9    # TikTok scaled up: 60% over plan, CAC up 102%
```

## Three ways to schedule it

Each run first **collects the latest data** (Demo 1), then builds the report, so the pipeline is end to end:
collect → clean → analyze → report.

**macOS / Linux: cron** (every Monday at 8:00)
```
0 8 * * 1  cd /path/to/sam-vibe-coding && python demos/01_collect_data/fetch_smiley.py && python demos/04_automation/weekly_report.py
```

**Windows: Task Scheduler** (PowerShell, run once)
```powershell
$a = New-ScheduledTaskAction -Execute "python" -Argument "demos\04_automation\weekly_report.py" -WorkingDirectory "C:\path\to\sam-vibe-coding"
$t = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday -At 8am
Register-ScheduledTask -TaskName "Smiley weekly report" -Action $a -Trigger $t
```

**In the cloud: GitHub Actions.** See `.github/workflows/weekly-report.yml`. It collects the data, then builds the report. It is set to manual (`workflow_dispatch`)
so it never runs by surprise. Uncomment `schedule:` to run it every Monday. Put the Slack webhook in
*Settings → Secrets → Actions* as `SLACK_WEBHOOK_URL`, never in code.
