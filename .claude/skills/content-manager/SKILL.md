---
name: content-manager
description: Autonomous content lifecycle management for Saint Toba content engine. Monitors Notion content database, applies quality checks, and prepares content for multi-channel distribution.
trigger: daily cron (9 AM UTC) via cursor-subscriptions timer
dependencies: Notion API, humanizer skill
author: Saint Toba Content Engine
version: 1.0.0
---

# Content Manager

Automates the content lifecycle from draft to distribution-ready. This skill
runs as an autonomous agent every day, checking for new content, running
quality passes, and preparing optimized versions for each distribution channel.

## What It Does

1. **Content Discovery** — queries Notion content database for new and
   updated articles in the pipeline

2. **Quality Assurance** — runs the humanizer skill on drafts to catch
   AI tells before human review

3. **Multi-Format Generation** — creates channel-specific versions:
   - Email newsletter format (HTML)
   - Social media snippets (Twitter/LinkedIn)
   - SEO-optimized metadata
   - Plain text alternatives

4. **Distribution Preparation** — tags content as ready, updates status,
   and queues for the distribution engine

## Notion Database Schema

The skill expects a Notion database with these properties:

- **Title** (title) — article headline
- **Status** (select) — draft | review | approved | distributed
- **Content** (rich text) — article body
- **Publish Date** (date) — scheduled publication
- **Channels** (multi-select) — email, blog, twitter, linkedin
- **Author** (person) — content creator
- **Topics** (multi-select) — content categories
- **Last Checked** (date) — last automation run
- **Quality Score** (number) — humanizer pass result

## How to Use

### Automated (Recommended)

Set up daily cron job:
```bash
# This would be configured via cursor-subscriptions API
# The agent will run this automatically every day at 9 AM UTC
```

### Manual Execution

```bash
python3 .claude/skills/content-manager/manager.py --mode check
python3 .claude/skills/content-manager/manager.py --mode process
python3 .claude/skills/content-manager/manager.py --dry-run  # test mode
```

### Parameters

- `--mode check` — only scan for new content, no changes
- `--mode process` — full pipeline including updates
- `--dry-run` — simulate without writing to Notion
- `--content-id <id>` — process specific content item
- `--verbose` — detailed logging

## Output

The skill logs to `.claude/skills/content-manager/logs/` with:
- Content items processed
- Humanizer results
- Generated assets
- Errors and warnings
- Notion update confirmations

## Integration Points

### Upstream (Inputs)
- Notion content database → source of truth
- Humanizer skill → quality validation

### Downstream (Outputs)
- Distribution engine → receives prepared content
- Analytics reporter → tracks processing metrics
- Email templates → populated with content

## Configuration

Edit `config.json` to customize:
- Notion database ID
- Status field mappings
- Channel definitions
- Template paths
- Quality thresholds

## Example Workflow

```
Day 1, 9 AM UTC:
├─ Query Notion for Status = "approved"
├─ Found 3 new articles
├─ For each article:
│  ├─ Run humanizer scan
│  ├─ Generate email version (templates/email.html)
│  ├─ Generate social snippets (templates/social.txt)
│  ├─ Extract SEO metadata
│  └─ Update Status to "distribution-ready"
└─ Log: "Processed 3 articles, 2 passed humanizer, 1 needs review"
```

## Error Handling

- **Notion API failure** → retry 3x with exponential backoff
- **Humanizer errors** → log and continue, flag for manual review
- **Template rendering** → use fallback templates
- **Missing required fields** → skip item, alert in log

## Monitoring

The skill tracks:
- Articles processed per run
- Average quality scores
- Processing time per article
- Error rates by type
- API call usage

Daily summary posted to Notion analytics dashboard.
