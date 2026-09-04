#!/usr/bin/env python3
"""
Demo: How to Set Up Programmatic Marketing Cron Jobs
This script demonstrates the cursor-subscriptions API calls needed to set up
autonomous marketing automation.

Run this within a Cloud Agent session with access to cursor-subscriptions.
"""

import json


def demo_setup_daily_content_manager():
    """
    Example 1: Set up daily content check at 9 AM UTC
    
    This creates a recurring timer that runs the Content Manager skill
    every day to process approved content through the pipeline.
    """
    print("=" * 80)
    print("EXAMPLE 1: Daily Content Manager")
    print("=" * 80)
    print()
    print("Description: Runs every day at 9 AM UTC to process approved content")
    print()
    print("CallDynamicTool configuration:")
    print()
    
    config = {
        "namespace": "cursor-subscriptions",
        "toolName": "subscribe_timer",
        "arguments": {
            "name": "daily-content-check",
            "prompt": (
                "Run the Content Manager skill to check for new approved content in Notion, "
                "run humanizer quality checks, generate email and social versions, extract "
                "SEO metadata, and update content status. "
                "Execute: cd /workspace && python3 .claude/skills/content-manager/manager.py --mode process"
            ),
            "cron": "0 9 * * *"
        }
    }
    
    print(json.dumps(config, indent=2))
    print()


def demo_setup_weekly_analytics():
    """
    Example 2: Set up weekly analytics report (Monday 10 AM UTC)
    """
    print("=" * 80)
    print("EXAMPLE 2: Weekly Analytics Report")
    print("=" * 80)
    print()
    print("Description: Generates performance report every Monday at 10 AM UTC")
    print()
    print("CallDynamicTool configuration:")
    print()
    
    config = {
        "namespace": "cursor-subscriptions",
        "toolName": "subscribe_timer",
        "arguments": {
            "name": "weekly-analytics-report",
            "prompt": (
                "Generate the weekly analytics report for Saint Toba content engine. "
                "Query Notion for content published in the past week, analyze engagement metrics "
                "(email opens, clicks, social shares), identify top performers, calculate growth, "
                "and create a summary report in the Notion analytics dashboard. "
                "Include: top 5 content pieces, engagement trends, channel performance comparison, "
                "audience growth stats, and recommendations for the coming week."
            ),
            "cron": "0 10 * * 1"
        }
    }
    
    print(json.dumps(config, indent=2))
    print()


def demo_setup_monthly_review():
    """
    Example 3: Set up monthly comprehensive review
    """
    print("=" * 80)
    print("EXAMPLE 3: Monthly Comprehensive Review")
    print("=" * 80)
    print()
    print("Description: Strategic review on the 1st of each month at 10 AM UTC")
    print()
    print("CallDynamicTool configuration:")
    print()
    
    config = {
        "namespace": "cursor-subscriptions",
        "toolName": "subscribe_timer",
        "arguments": {
            "name": "monthly-content-review",
            "prompt": (
                "Conduct monthly comprehensive review of Saint Toba content engine. "
                "Create a detailed Notion page with: "
                "1) Content production stats (articles published, word count, topics covered), "
                "2) Engagement analysis (avg open rates, CTR trends, engagement by channel), "
                "3) Audience insights (subscriber growth, segment analysis, churn), "
                "4) Channel performance (email vs blog vs social comparison), "
                "5) Top 10 content pieces by engagement, "
                "6) ROI estimates and value generated, "
                "7) Content library health (gaps, opportunities, updates needed), "
                "8) Strategic recommendations for next month. "
                "Format as a structured Notion page with charts, tables, and actionable insights."
            ),
            "cron": "0 10 1 * *"
        }
    }
    
    print(json.dumps(config, indent=2))
    print()


def demo_list_subscriptions():
    """
    Example 4: How to list active subscriptions
    """
    print("=" * 80)
    print("EXAMPLE 4: List Active Subscriptions")
    print("=" * 80)
    print()
    print("Description: View all active timers and subscriptions")
    print()
    print("CallDynamicTool configuration:")
    print()
    
    config = {
        "namespace": "cursor-subscriptions",
        "toolName": "list_subscriptions",
        "arguments": {}
    }
    
    print(json.dumps(config, indent=2))
    print()


def demo_unsubscribe():
    """
    Example 5: How to remove a subscription
    """
    print("=" * 80)
    print("EXAMPLE 5: Remove a Subscription")
    print("=" * 80)
    print()
    print("Description: Cancel a specific timer")
    print()
    print("CallDynamicTool configuration:")
    print()
    
    config = {
        "namespace": "cursor-subscriptions",
        "toolName": "unsubscribe",
        "arguments": {
            "subscriptionId": "<subscription_id_from_list>"
        }
    }
    
    print(json.dumps(config, indent=2))
    print()
    print("Note: Get subscriptionId from list_subscriptions output")
    print()


def demo_one_time_reminder():
    """
    Example 6: One-time reminder (not recurring)
    """
    print("=" * 80)
    print("EXAMPLE 6: One-Time Reminder")
    print("=" * 80)
    print()
    print("Description: Single execution after delay (e.g., 'remind me in 1 hour')")
    print()
    print("CallDynamicTool configuration:")
    print()
    
    config = {
        "namespace": "cursor-subscriptions",
        "toolName": "subscribe_timer",
        "arguments": {
            "name": "content-review-reminder",
            "prompt": (
                "Check if the weekly content review is complete. "
                "Look for the Notion page titled 'Week of [date] Review' "
                "and send a summary if found, or remind to complete it if not."
            ),
            "delaySeconds": 3600,  # 1 hour
            "once": True  # Fire only once, then remove
        }
    }
    
    print(json.dumps(config, indent=2))
    print()


def main():
    print("\n" + "=" * 80)
    print("PROGRAMMATIC MARKETING CRON JOB SETUP DEMO")
    print("Saint Toba Content Engine")
    print("=" * 80)
    print()
    print("This demo shows how to use cursor-subscriptions API to set up")
    print("autonomous marketing automation. Copy these configurations into")
    print("a Cloud Agent session using CallDynamicTool.")
    print()
    
    # Show all examples
    demo_setup_daily_content_manager()
    demo_setup_weekly_analytics()
    demo_setup_monthly_review()
    demo_list_subscriptions()
    demo_unsubscribe()
    demo_one_time_reminder()
    
    print("=" * 80)
    print("CRON SYNTAX REFERENCE")
    print("=" * 80)
    print()
    print("Format: minute hour day_of_month month day_of_week")
    print()
    print("Special characters:")
    print("  *     - any value")
    print("  ,     - value list (e.g., 1,3,5)")
    print("  -     - range (e.g., 1-5)")
    print("  /     - step (e.g., */15 = every 15 minutes)")
    print()
    print("Examples:")
    print("  0 9 * * *      - Every day at 9 AM")
    print("  0 10 * * 1     - Every Monday at 10 AM")
    print("  0 10 1 * *     - 1st of month at 10 AM")
    print("  0 */6 * * *    - Every 6 hours")
    print("  */30 * * * *   - Every 30 minutes")
    print("  0 0 * * 0      - Every Sunday at midnight")
    print()
    print("=" * 80)
    print()
    print("For more information:")
    print("  - Content Manager docs: .claude/skills/content-manager/SKILL.md")
    print("  - Full analysis: PROGRAMMATIC_MARKETING_ANALYSIS.md")
    print("  - Setup guide: python3 .claude/skills/content-manager/setup_cron.py --guide")
    print()
    print("=" * 80)


if __name__ == "__main__":
    main()
