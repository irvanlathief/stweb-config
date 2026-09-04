# Programmatic Marketing for Saint Toba Content Engine

Autonomous marketing automation system that runs as scheduled Cloud Agent workflows. This repository contains skills and configurations for automated content management, distribution, and analytics.

## Overview

This system enables autonomous programmatic marketing through:

- **Content Management** - Automated quality checks, multi-format generation, and distribution preparation
- **Scheduled Execution** - Daily/weekly/monthly cron jobs via cursor-subscriptions
- **Multi-Channel Distribution** - Email, social media, blog automation
- **Analytics & Reporting** - Automated performance tracking and insights

## Repository Structure

```
stweb-config/
├── .claude/
│   └── skills/
│       ├── humanizer/              # AI content cleanup (existing)
│       │   ├── SKILL.md
│       │   └── scan.py
│       └── content-manager/        # Content lifecycle automation (new)
│           ├── SKILL.md            # Skill documentation
│           ├── manager.py          # Main automation script
│           ├── config.json         # Configuration
│           ├── setup_cron.py       # Cron job setup helper
│           ├── templates/          # Email & social templates
│           │   ├── email.html
│           │   ├── newsletter.html
│           │   └── social.txt
│           └── utils/              # Helper modules
│               ├── notion_client.py
│               ├── content_parser.py
│               └── metadata_extractor.py
├── PROGRAMMATIC_MARKETING_ANALYSIS.md  # Comprehensive analysis & proposal
└── README.md                           # This file
```

## Quick Start

### 1. Explore the Analysis

Read the comprehensive proposal:

```bash
cat PROGRAMMATIC_MARKETING_ANALYSIS.md
```

This document covers:
- Current capabilities and available APIs
- Programmatic marketing opportunities
- System architecture and design
- Implementation roadmap
- Cron job configurations

### 2. Review Content Manager Skill

The content manager is a fully-implemented prototype:

```bash
cd .claude/skills/content-manager
cat SKILL.md                    # Read skill documentation
python3 setup_cron.py           # View cron job configurations
python3 setup_cron.py --guide   # Read setup guide
```

### 3. Test Locally (Dry Run)

```bash
# Check configuration
python3 manager.py --mode check --dry-run --verbose

# Simulate processing
python3 manager.py --mode process --dry-run
```

## Features

### Content Manager Skill

**Automated Daily Tasks (9 AM UTC):**
- Query Notion for approved content
- Run humanizer quality checks
- Generate email versions (HTML newsletters)
- Create social media snippets (Twitter, LinkedIn)
- Extract SEO metadata
- Update Notion database status

**Components:**
- `manager.py` - Main orchestration engine
- `notion_client.py` - Notion API wrapper
- `content_parser.py` - Format conversion (Notion → HTML → Social)
- `metadata_extractor.py` - SEO optimization

**Templates:**
- Email newsletter (HTML)
- Single article email
- Social media posts (multi-platform)

### Cron Job Schedules

| Job | Schedule | Description |
|-----|----------|-------------|
| Daily Content Check | `0 9 * * *` | Process approved content through pipeline |
| Weekly Analytics | `0 10 * * 1` | Generate performance reports (Mondays) |
| Monthly Review | `0 10 1 * *` | Comprehensive analysis (1st of month) |
| Hourly Health Check | `0 * * * *` | Monitor system health and APIs |

## Setup Instructions

### Prerequisites

1. **Authenticate MCP Services** (in Cursor Dashboard)
   - Notion integration
   - Gmail OAuth
   - Google Drive API
   - Google Calendar API

2. **Configure Notion Workspace**
   - Create Content Database with required schema
   - Set up Campaign Tracker
   - Build Analytics Dashboard

3. **Set Environment Variables** (Cursor Dashboard > Secrets)
   ```
   NOTION_API_TOKEN=your_token
   NOTION_CONTENT_DB_ID=your_db_id
   GMAIL_CLIENT_ID=your_client_id
   GMAIL_CLIENT_SECRET=your_secret
   ```

### Installation

**Step 1: Configure the Skill**

Edit `.claude/skills/content-manager/config.json`:
```json
{
  "notion": {
    "database_id": "your_notion_db_id_here"
  }
}
```

**Step 2: Set Up Cron Jobs**

In a Cloud Agent session, use the cursor-subscriptions API:

```python
# Example: Daily content check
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

**Step 3: Verify**

```python
# List active subscriptions
CallDynamicTool({
    "namespace": "cursor-subscriptions",
    "toolName": "list_subscriptions"
})
```

**Step 4: Monitor**

Check logs after first run:
```bash
tail -f .claude/skills/content-manager/logs/content-manager-*.log
```

## Usage

### Manual Execution

```bash
# Check for new content (no changes)
python3 .claude/skills/content-manager/manager.py --mode check

# Process content through pipeline
python3 .claude/skills/content-manager/manager.py --mode process

# Dry run (test without changes)
python3 .claude/skills/content-manager/manager.py --dry-run

# Process specific content item
python3 .claude/skills/content-manager/manager.py --content-id abc123

# Verbose logging
python3 .claude/skills/content-manager/manager.py --verbose
```

### Automated Execution

Once cron jobs are set up via cursor-subscriptions, the system runs autonomously:

- **Daily (9 AM UTC)**: Content pipeline runs automatically
- **Weekly (Mon 10 AM)**: Analytics report generated
- **Monthly (1st, 10 AM)**: Strategic review conducted
- **Hourly**: Health checks and monitoring

### View Cron Job Status

Within a Cloud Agent:
```python
CallDynamicTool({
    "namespace": "cursor-subscriptions",
    "toolName": "list_subscriptions"
})
```

## Notion Database Schema

The Content Manager expects a Notion database with these properties:

| Property | Type | Description |
|----------|------|-------------|
| Title | title | Article headline |
| Status | select | draft, review, approved, distributed |
| Content | rich text | Article body |
| Publish Date | date | Scheduled publication |
| Channels | multi-select | email, blog, twitter, linkedin |
| Author | person | Content creator |
| Topics | multi-select | Content categories |
| Last Checked | date | Last automation run |
| Quality Score | number | Humanizer pass result (1-10) |

## API Integrations

### Available (Require Authentication)

- **Notion** - Content database, task tracking, analytics dashboards
- **Gmail** - Email campaigns, newsletters
- **Google Drive** - Asset storage, templates
- **Google Calendar** - Publishing schedules

### Ready to Use

- **cursor-subscriptions** - Cron jobs, timers, event monitoring

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│          PROGRAMMATIC MARKETING AGENT                   │
│                                                         │
│  Daily Cron (9 AM UTC) via cursor-subscriptions        │
└─────────────────────────────────────────────────────────┘
                         │
         ┌───────────────┼───────────────┐
         │               │               │
    ┌────▼────┐    ┌─────▼─────┐   ┌────▼─────┐
    │ Content │    │Distribution│   │Analytics │
    │ Manager │    │   Engine   │   │ Reporter │
    └────┬────┘    └─────┬──────┘   └────┬─────┘
         │               │               │
    ┌────▼──────────┬────▼────────┬──────▼───────┐
    │               │             │              │
┌───▼───┐     ┌─────▼────┐  ┌────▼────┐  ┌──────▼──────┐
│Notion │     │  Gmail   │  │  Drive  │  │  Calendar   │
│  API  │     │   API    │  │   API   │  │     API     │
└───────┘     └──────────┘  └─────────┘  └─────────────┘
```

## Roadmap

### Phase 1: Foundation ✅
- [x] Content Manager skill structure
- [x] Notion integration framework
- [x] Template system
- [x] Cron job configuration
- [x] Documentation

### Phase 2: Distribution Engine
- [ ] Email campaign automation
- [ ] Social media posting
- [ ] Publishing scheduler
- [ ] Delivery tracking

### Phase 3: Analytics & Reporting
- [ ] Metrics collection
- [ ] Performance dashboards
- [ ] Automated insights
- [ ] Optimization recommendations

### Phase 4: Advanced Features
- [ ] A/B testing automation
- [ ] Predictive send-time optimization
- [ ] Content recommendation engine
- [ ] Multi-language support

## Monitoring

### Daily Checks
- Content manager logs for errors
- API quota usage
- Distribution success rates

### Weekly Reviews
- Performance metrics
- Content effectiveness
- Audience engagement

### Monthly Audits
- System health and uptime
- Feature utilization
- Strategic optimization

## Troubleshooting

### Common Issues

**Notion API Connection Failed**
- Verify `NOTION_API_TOKEN` in Cursor Dashboard secrets
- Check integration permissions in Notion
- Confirm database_id in config.json

**No Content Items Found**
- Verify Notion database ID is correct
- Check Status field has "approved" option
- Ensure database is shared with integration

**Humanizer Not Running**
- Verify path to `../humanizer/scan.py`
- Check Python version (requires 3.7+)
- Confirm humanizer skill is in repository

**Cron Jobs Not Firing**
- Validate cron expression syntax
- Check subscription is active with `list_subscriptions`
- Verify Cloud Agent has necessary permissions

## Contributing

To extend this system:

1. **Add New Skills** - Create under `.claude/skills/your-skill/`
2. **Follow Pattern** - Use existing skills as templates
3. **Document** - Include SKILL.md with usage
4. **Test** - Dry run before production
5. **Update README** - Keep documentation current

## Resources

- **Analysis Document**: `PROGRAMMATIC_MARKETING_ANALYSIS.md`
- **Content Manager**: `.claude/skills/content-manager/SKILL.md`
- **Setup Guide**: Run `python3 .claude/skills/content-manager/setup_cron.py --guide`
- **Notion API**: https://developers.notion.com
- **Cursor Cloud Agents**: https://cursor.com/agents

## License

MIT License - Use freely for your content engine needs.

## Questions & Support

For questions about implementation or to customize for your specific use case, refer to the "Questions for Refinement" section in `PROGRAMMATIC_MARKETING_ANALYSIS.md`.

---

**Built for autonomous marketing at Saint Toba** 🚀
