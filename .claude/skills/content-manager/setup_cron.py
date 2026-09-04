#!/usr/bin/env python3
"""
Setup Programmatic Marketing Cron Jobs
Configure autonomous agent workflows via cursor-subscriptions
"""

import json
import sys
from datetime import datetime


def setup_daily_content_check():
    """
    Set up daily content check cron job (9 AM UTC)
    
    This would use cursor-subscriptions subscribe_timer API to create
    a recurring timer that runs the content manager every day.
    """
    config = {
        "name": "daily-content-check",
        "prompt": (
            "Run the content manager skill to check for new approved content, "
            "run humanizer passes, generate distribution versions, and update "
            "the Notion database. Execute: "
            "python3 .claude/skills/content-manager/manager.py --mode process"
        ),
        "cron": "0 9 * * *",  # 9 AM UTC daily
        "description": "Daily content pipeline automation"
    }
    
    return config


def setup_weekly_analytics():
    """
    Set up weekly analytics report (Monday 10 AM UTC)
    """
    config = {
        "name": "weekly-analytics-report",
        "prompt": (
            "Generate the weekly analytics report for Saint Toba content engine. "
            "Analyze content performance, engagement metrics, and create summary "
            "in Notion. This includes: email open rates, click-through rates, "
            "top performing content, audience growth, and recommendations for next week."
        ),
        "cron": "0 10 * * 1",  # Monday 10 AM UTC
        "description": "Weekly performance analysis and reporting"
    }
    
    return config


def setup_monthly_review():
    """
    Set up monthly comprehensive review (1st of month, 10 AM UTC)
    """
    config = {
        "name": "monthly-content-review",
        "prompt": (
            "Conduct monthly comprehensive review of Saint Toba content engine. "
            "Generate detailed analytics dashboard in Notion including: "
            "- Monthly content production stats\n"
            "- Engagement trends and comparisons\n"
            "- Audience growth and segmentation analysis\n"
            "- Channel performance (email vs social vs blog)\n"
            "- ROI calculations\n"
            "- Strategic recommendations for next month\n"
            "- Content library audit and optimization suggestions"
        ),
        "cron": "0 10 1 * *",  # 1st of month, 10 AM UTC
        "description": "Monthly strategic review and planning"
    }
    
    return config


def setup_hourly_monitoring():
    """
    Set up hourly health check and monitoring
    """
    config = {
        "name": "hourly-health-check",
        "prompt": (
            "Quick health check for programmatic marketing system: "
            "- Check for any failed distribution jobs\n"
            "- Monitor API quotas (Notion, Gmail, etc.)\n"
            "- Alert on anomalies (bounce rates, errors)\n"
            "- Restart any stuck processes\n"
            "Run: python3 .claude/skills/health-monitor.py"
        ),
        "cron": "0 * * * *",  # Every hour
        "description": "System health monitoring"
    }
    
    return config


def print_subscription_setup():
    """
    Print instructions for setting up subscriptions via Claude Code
    """
    print("=" * 80)
    print("PROGRAMMATIC MARKETING CRON JOB SETUP")
    print("=" * 80)
    print()
    print("To set up autonomous marketing agent workflows, use the cursor-subscriptions")
    print("timer API within a Cloud Agent session. Here are the configurations:")
    print()
    
    jobs = [
        ("Daily Content Check", setup_daily_content_check()),
        ("Weekly Analytics", setup_weekly_analytics()),
        ("Monthly Review", setup_monthly_review()),
        ("Hourly Health Check", setup_hourly_monitoring()),
    ]
    
    for job_name, config in jobs:
        print(f"\n### {job_name}")
        print("-" * 80)
        print(f"Schedule: {config['cron']}")
        print(f"Description: {config['description']}")
        print()
        print("CallDynamicTool command:")
        print(json.dumps({
            "namespace": "cursor-subscriptions",
            "toolName": "subscribe_timer",
            "arguments": config
        }, indent=2))
        print()
    
    print("=" * 80)
    print("\nCRON SCHEDULE REFERENCE:")
    print("-" * 80)
    print("Format: minute hour day_of_month month day_of_week")
    print()
    print("Examples:")
    print("  0 9 * * *     - Daily at 9 AM UTC")
    print("  0 10 * * 1    - Every Monday at 10 AM UTC")
    print("  0 10 1 * *    - 1st of month at 10 AM UTC")
    print("  0 * * * *     - Every hour")
    print("  */30 * * * *  - Every 30 minutes")
    print("=" * 80)


def generate_setup_guide():
    """
    Generate a comprehensive setup guide
    """
    guide = """
# Programmatic Marketing Setup Guide

## Prerequisites

1. **Authenticate MCP Services**
   - Notion: Set up integration and add to Cursor Dashboard
   - Gmail: Configure OAuth and add credentials
   - Google Drive: Enable API and authenticate
   - Google Calendar: Set up service account

2. **Create Notion Workspace**
   - Content Database (see schema in .claude/skills/content-manager/SKILL.md)
   - Campaign Tracker
   - Analytics Dashboard
   - Audience Segments

3. **Environment Variables**
   Set these in Cursor Dashboard > Cloud Agents > Secrets:
   - NOTION_API_TOKEN
   - NOTION_CONTENT_DB_ID
   - GMAIL_CLIENT_ID
   - GMAIL_CLIENT_SECRET
   - GMAIL_REFRESH_TOKEN

## Installation Steps

### Step 1: Test Content Manager Locally

```bash
cd /workspace/.claude/skills/content-manager

# Test configuration
python3 manager.py --mode check --dry-run --verbose

# Process content (dry run)
python3 manager.py --mode process --dry-run
```

### Step 2: Set Up Cron Jobs

Within a Cloud Agent session, call the cursor-subscriptions API:

```python
# Daily content check
CallDynamicTool({
    "namespace": "cursor-subscriptions",
    "toolName": "subscribe_timer",
    "arguments": {
        "name": "daily-content-check",
        "prompt": "Run content manager: python3 .claude/skills/content-manager/manager.py --mode process",
        "cron": "0 9 * * *"
    }
})
```

### Step 3: Verify Subscriptions

List active timers:

```python
CallDynamicTool({
    "namespace": "cursor-subscriptions",
    "toolName": "list_subscriptions"
})
```

### Step 4: Monitor First Runs

Check logs after first execution:

```bash
tail -f .claude/skills/content-manager/logs/content-manager-*.log
```

## Troubleshooting

### Issue: Notion API authentication failed
**Solution:** Verify NOTION_API_TOKEN in secrets, check integration permissions

### Issue: No content items found
**Solution:** Verify database_id in config.json, check filter conditions

### Issue: Humanizer not running
**Solution:** Check path to humanizer/scan.py, verify Python version

### Issue: Timer not firing
**Solution:** Check cron expression syntax, verify subscription is active

## Monitoring & Maintenance

### Daily
- Check content manager logs for errors
- Verify content items processed successfully
- Monitor API quota usage

### Weekly
- Review analytics reports
- Check for stale subscriptions
- Update content templates if needed

### Monthly
- Audit full system performance
- Review and adjust cron schedules
- Update skill configurations

## Next Steps

1. **Add Distribution Engine**
   - Create `.claude/skills/distribution-engine/`
   - Implement email campaign automation
   - Set up social media posting

2. **Build Analytics Reporter**
   - Create `.claude/skills/analytics-reporter/`
   - Connect to analytics APIs
   - Automate report generation

3. **Expand Capabilities**
   - A/B testing automation
   - Predictive send-time optimization
   - Content recommendation engine
   - Audience segmentation ML

## Resources

- Content Manager Skill: `.claude/skills/content-manager/SKILL.md`
- Main Analysis: `PROGRAMMATIC_MARKETING_ANALYSIS.md`
- Notion API Docs: https://developers.notion.com
- Cursor Subscriptions: Check dynamic tool catalog
"""
    
    return guide


if __name__ == "__main__":
    if "--guide" in sys.argv:
        print(generate_setup_guide())
    else:
        print_subscription_setup()
