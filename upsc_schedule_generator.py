#!/usr/bin/env python3
"""
UPSC CSE 2027 Dynamic Study Schedule Generator
Generates a personalized 7-day study schedule with configurable parameters
"""

from datetime import datetime, timedelta
from typing import Dict, List, Tuple


def generate_upsc_schedule(
    pending_static_subject: str = "Economics",
    optional_name: str = "Your Optional Subject",
    work_time_placeholder: str = "2:00 PM - 4:00 PM",
    start_date: datetime = None
) -> str:
    """
    Generate a 7-day UPSC study schedule with dynamic parameters.
    
    Args:
        pending_static_subject: The subject to focus on in Block 3 (default: Economics)
        optional_name: Name of the optional subject (default: Your Optional Subject)
        work_time_placeholder: Time slot for part-time work (default: 2:00 PM - 4:00 PM)
        start_date: Starting date for the schedule (default: next Monday)
    
    Returns:
        Formatted schedule as a markdown string
    """
    
    # Calculate start date (next Monday if not provided)
    if start_date is None:
        today = datetime.now()
        days_until_monday = (7 - today.weekday()) % 7
        if days_until_monday == 0:
            days_until_monday = 7
        start_date = today + timedelta(days=days_until_monday)
    
    # Define weekday structure (Monday - Friday)
    weekday_schedule = {
        "total_hours": 5.0,
        "blocks": [
            {
                "name": "Block 1: Primary Core Static (Geography)",
                "duration": 2.5,
                "time_slot": "6:30 AM - 9:00 AM",
                "focus": "Geography NCERTs - New chapters (Pass 1 & Pass 2 notes)",
                "strategy": "Focus on completion, not perfection. Make concise notes."
            },
            {
                "name": "WORK TIME",
                "duration": 2.0,
                "time_slot": work_time_placeholder,
                "focus": "Part-time job commitment",
                "strategy": "Non-negotiable work hours"
            },
            {
                "name": "Block 2: Revision & Review",
                "duration": 1.0,
                "time_slot": "7:00 PM - 8:00 PM",
                "focus": "Polity Revision (notes/PYQs) OR Geography Pass 3 (yesterday's notes)",
                "strategy": "Active recall. Test yourself with PYQs."
            },
            {
                "name": f"Block 3: Pending Static ({pending_static_subject})",
                "duration": 1.5,
                "time_slot": "8:30 PM - 10:00 PM",
                "focus": f"{pending_static_subject} - Pass 1 reading only, minimal notes",
                "strategy": "Quick reading for familiarity. Don't get stuck on details."
            }
        ]
    }
    
    # Define weekend structure
    saturday_schedule = {
        "total_hours": 7.0,
        "blocks": [
            {
                "name": f"Optional Paper I: {optional_name} (Static/Theory)",
                "duration": 3.0,
                "time_slot": "7:00 AM - 10:00 AM",
                "focus": "Core concepts, theories, and foundational topics",
                "strategy": "Build strong conceptual foundation. Make structured notes."
            },
            {
                "name": "Current Affairs (Weekly Compilation)",
                "duration": 2.0,
                "time_slot": "11:00 AM - 1:00 PM",
                "focus": "Weekly CA compilation + Linking with static subjects",
                "strategy": "Focus on Mains-relevant issues. Practice linking."
            },
            {
                "name": "Art & Culture / Society",
                "duration": 2.0,
                "time_slot": "4:00 PM - 6:00 PM",
                "focus": "Smaller NCERT modules (Art & Culture / Indian Society)",
                "strategy": "Complete smaller topics. Build diverse knowledge base."
            }
        ]
    }
    
    sunday_schedule = {
        "total_hours": 6.5,
        "blocks": [
            {
                "name": f"Optional Paper II: {optional_name} (Application/Contemporary)",
                "duration": 3.0,
                "time_slot": "7:00 AM - 10:00 AM",
                "focus": "Contemporary issues, case studies, and application-based topics",
                "strategy": "Practice answer writing. Link theory with current events."
            },
            {
                "name": "Dedicated Polity Revision",
                "duration": 2.0,
                "time_slot": "11:00 AM - 1:00 PM",
                "focus": "Active recall of core Polity concepts + Constitution articles",
                "strategy": "Use flashcards, mind maps. Test with PYQs."
            },
            {
                "name": "Buffer / Prelims MCQs / Backlog",
                "duration": 1.5,
                "time_slot": "4:00 PM - 5:30 PM",
                "focus": "Catch up on pending topics OR practice Prelims MCQs",
                "strategy": "Flexible slot. Use for what's most needed."
            }
        ]
    }
    
    # Generate the schedule output
    schedule_output = []
    schedule_output.append("# 🎯 UPSC CSE 2027 - Dynamic 7-Day Study Schedule")
    schedule_output.append(f"\n**Generated on:** {datetime.now().strftime('%B %d, %Y')}")
    schedule_output.append(f"**Schedule Start Date:** {start_date.strftime('%A, %B %d, %Y')}")
    schedule_output.append(f"\n**Current Configuration:**")
    schedule_output.append(f"- Pending Static Subject: **{pending_static_subject}**")
    schedule_output.append(f"- Optional Subject: **{optional_name}**")
    schedule_output.append(f"- Work Time: **{work_time_placeholder}**")
    schedule_output.append(f"\n---\n")
    
    # Weekday schedule (Monday - Friday)
    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    for i, day in enumerate(weekdays):
        current_date = start_date + timedelta(days=i)
        schedule_output.append(f"\n## 📅 {day} ({current_date.strftime('%B %d')})")
        schedule_output.append(f"**Total Study Time:** {weekday_schedule['total_hours']} hours\n")
        
        for block in weekday_schedule['blocks']:
            schedule_output.append(f"### {block['name']}")
            schedule_output.append(f"- **Time:** {block['time_slot']}")
            schedule_output.append(f"- **Duration:** {block['duration']} hours")
            schedule_output.append(f"- **Focus:** {block['focus']}")
            schedule_output.append(f"- **Strategy:** {block['strategy']}")
            schedule_output.append("")
    
    # Saturday schedule
    saturday_date = start_date + timedelta(days=5)
    schedule_output.append(f"\n## 📅 Saturday ({saturday_date.strftime('%B %d')})")
    schedule_output.append(f"**Total Study Time:** {saturday_schedule['total_hours']} hours")
    schedule_output.append("**Focus:** Optional Subject + Current Affairs + Art & Culture\n")
    
    for block in saturday_schedule['blocks']:
        schedule_output.append(f"### {block['name']}")
        schedule_output.append(f"- **Time:** {block['time_slot']}")
        schedule_output.append(f"- **Duration:** {block['duration']} hours")
        schedule_output.append(f"- **Focus:** {block['focus']}")
        schedule_output.append(f"- **Strategy:** {block['strategy']}")
        schedule_output.append("")
    
    # Sunday schedule
    sunday_date = start_date + timedelta(days=6)
    schedule_output.append(f"\n## 📅 Sunday ({sunday_date.strftime('%B %d')})")
    schedule_output.append(f"**Total Study Time:** {sunday_schedule['total_hours']} hours")
    schedule_output.append("**Focus:** Optional Subject + Polity Revision + Buffer\n")
    
    for block in sunday_schedule['blocks']:
        schedule_output.append(f"### {block['name']}")
        schedule_output.append(f"- **Time:** {block['time_slot']}")
        schedule_output.append(f"- **Duration:** {block['duration']} hours")
        schedule_output.append(f"- **Focus:** {block['focus']}")
        schedule_output.append(f"- **Strategy:** {block['strategy']}")
        schedule_output.append("")
    
    # Weekly summary
    total_weekly_hours = (weekday_schedule['total_hours'] * 5) + saturday_schedule['total_hours'] + sunday_schedule['total_hours']
    schedule_output.append("\n---\n")
    schedule_output.append("## 📊 Weekly Summary")
    schedule_output.append(f"- **Total Study Hours:** {total_weekly_hours} hours")
    schedule_output.append(f"- **Weekday Average:** {weekday_schedule['total_hours']} hours/day")
    schedule_output.append(f"- **Weekend Total:** {saturday_schedule['total_hours'] + sunday_schedule['total_hours']} hours")
    schedule_output.append(f"- **Work Commitment:** {weekday_schedule['blocks'][1]['duration'] * 5} hours/week")
    
    # Subject-wise breakdown
    schedule_output.append("\n### 📚 Subject-wise Time Allocation")
    schedule_output.append(f"- **Geography (Core Static):** {2.5 * 5} hours")
    schedule_output.append(f"- **{pending_static_subject} (Pending Static):** {1.5 * 5} hours")
    schedule_output.append(f"- **Polity Revision:** {1.0 * 5 + 2.0} hours")
    schedule_output.append(f"- **{optional_name}:** {3.0 + 3.0} hours")
    schedule_output.append(f"- **Current Affairs:** {2.0} hours")
    schedule_output.append(f"- **Art & Culture / Society:** {2.0} hours")
    schedule_output.append(f"- **Buffer / Prelims:** {1.5} hours")
    
    # Semester exam protocol
    schedule_output.append("\n---\n")
    schedule_output.append("## ⚠️ SEMESTER EXAM PROTOCOL")
    schedule_output.append("\n**When semester exams approach (2-3 weeks before):**")
    schedule_output.append("1. **PAUSE** Block 3 (Pending Static) completely")
    schedule_output.append("2. **REDUCE** Block 1 (Geography) to 1.5 hours (focus on revision only)")
    schedule_output.append("3. **MAINTAIN** Block 2 (Polity Revision) - 30 minutes minimum")
    schedule_output.append("4. **WEEKEND:** Reduce Optional to 2 hours total (1 hour each day)")
    schedule_output.append("5. **PRIORITY:** Semester exams > UPSC during exam period")
    schedule_output.append("6. **RESUME:** Full schedule immediately after semester exams end")
    schedule_output.append("\n**Remember:** Semester performance matters for overall academic record.")
    
    # Key principles
    schedule_output.append("\n---\n")
    schedule_output.append("## 💡 Key Principles for Success")
    schedule_output.append("\n1. **Completion > Perfection:** Finish chapters rather than getting stuck on details")
    schedule_output.append("2. **Revision is King:** Multiple passes are better than one perfect read")
    schedule_output.append("3. **Active Recall:** Test yourself regularly with PYQs and flashcards")
    schedule_output.append("4. **Consistency:** 5 hours daily is better than 10 hours occasionally")
    schedule_output.append("5. **Flexibility:** Use Sunday buffer for catching up on backlogs")
    schedule_output.append("6. **Mains-First Approach:** Focus on understanding and answer writing")
    schedule_output.append("7. **Link Everything:** Connect static subjects with current affairs")
    schedule_output.append("\n**Target:** UPSC CSE 2027 - You have time to build a strong foundation!")
    
    return "\n".join(schedule_output)


def save_schedule_to_file(schedule: str, filename: str = "upsc_schedule.md") -> None:
    """
    Save the generated schedule to a markdown file.
    
    Args:
        schedule: The schedule string to save
        filename: Output filename (default: upsc_schedule.md)
    """
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(schedule)
    print(f"✅ Schedule saved to {filename}")


def main():
    """
    Main function to generate and display the schedule.
    Modify the parameters below to customize your schedule.
    """
    
    # ========== CUSTOMIZE YOUR SCHEDULE HERE ==========
    PENDING_STATIC = "Economics"  # Change to: History, Ethics, etc.
    OPTIONAL_SUBJECT = "Public Administration"  # Change to your optional
    WORK_TIME = "2:00 PM - 4:00 PM"  # Change to your work hours
    # ==================================================
    
    print("🎯 Generating UPSC CSE 2027 Study Schedule...\n")
    
    # Generate the schedule
    schedule = generate_upsc_schedule(
        pending_static_subject=PENDING_STATIC,
        optional_name=OPTIONAL_SUBJECT,
        work_time_placeholder=WORK_TIME
    )
    
    # Display the schedule
    print(schedule)
    
    # Save to file
    print("\n" + "="*60)
    save_schedule_to_file(schedule)
    print("="*60)
    
    print("\n💡 To customize your schedule, edit the variables in the main() function:")
    print("   - PENDING_STATIC: Change the Block 3 subject")
    print("   - OPTIONAL_SUBJECT: Change your optional subject name")
    print("   - WORK_TIME: Adjust your work hours")


if __name__ == "__main__":
    main()
