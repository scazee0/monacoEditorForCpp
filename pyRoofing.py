#!/usr/bin/env python3
"""
Texas Top Roofers - Interactive Call Script Assistant
Run this script in your terminal to have the full script at your fingertips.
Press numbers to navigate through different parts of the conversation.
"""

import os
import sys
import time

# ANSI color codes for better readability
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"

def clear_screen():
    """Clear terminal screen for cleaner experience"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Display the main header"""
    print(f"{BOLD}{CYAN}")
    print("=" * 65)
    print("       🏠 TEXAS TOP ROOFERS - CALL SCRIPT ASSISTANT 🏠")
    print("=" * 65)
    print(f"{RESET}")

def print_script_section(title, content, delay=0.01):
    """Print a script section with nice formatting"""
    print(f"\n{BOLD}{YELLOW}📋 {title}{RESET}")
    print(f"{BLUE}{'─' * 55}{RESET}")
    print(f"{GREEN}{content}{RESET}")
    print(f"{BLUE}{'─' * 55}{RESET}\n")

def wait_for_enter():
    """Pause and wait for user to press Enter"""
    input(f"\n{YELLOW}⏎ Press Enter to return to menu...{RESET}")

def slow_print(text, delay=0.02):
    """Print text with a slight typing effect for realism"""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# ============= SCRIPT SECTIONS =============

def show_opening():
    """Show the opening script section"""
    content = """Hey Name! Thank you for returning the call…

This is Omar with (Texas Top Roofers). We're reaching out earlier because 
we are going to be near (street name) this week and I just wanted to know 
if your rooftop was 9 years old like most of the area or if it was much older than that?

Ok and have you had the roof looked at within a year or two?

[If yes]: Ok were they able to notice anything unusual like leaks, stains or shingles missing?

[If asked "Where are you calling from?"]: 
Respond: (State Top Roofers)...(like the top of your home)"""
    print_script_section("📞 OPENING & ROOF AGE CHECK", content)

def show_free_inspection():
    """Show free inspection script"""
    content = """So what we do is quite simple, since we are already working on a couple of homes in the area…

We are doing a Free Courtesy Inspection (meaning there is no cost to the visit). 
We do a full inspection, we take pictures and videos to report what we find so that 
you can know the condition of your roof and how much life expectancy it has and then 
we move on to the next home.

You do mention your roof is at least (age) years old?
Ok and that's a shingles roof right?

So we take around 30 minutes per roof and provide you with all the details towards 
the end in case you have any questions."""
    print_script_section("🛠️ FREE COURTESY INSPECTION", content)

def show_scheduling():
    """Show scheduling script"""
    content = """I'm looking at the calendar for this week and………
it seems we have availability (tomorrow) OR (Thursday). 
Is it normally better for you in the morning or in the afternoons usually?

Ok (tomorrow Wednesday) in the (morning) I have… (provide 3 different time options and have them pick)
What works best for you and your spouse?

Ok and just to make sure I am speaking to the right person you are (full name) on (address)?"""
    print_script_section("📅 SCHEDULING THE VISIT", content)

def show_wrapup():
    """Show wrap-up and qualification script"""
    content = """Awesome!! So to wrap up here you're not in contract with any roofer at the time right?
Any strict HOA rules in the area?

Now in case of there being any damages, are you guys looking to pursue going insurance or 
would you guys consider out of pocket or possibly financing?

[If insurance route]: Ok so the home is insured right? Do you remember the insurance name?

Cool so we will see you on (date and time) you have a great rest of your day!!!"""
    print_script_section("✅ WRAP-UP & QUALIFICATION", content)

def show_objection_1():
    """Objection: Not interested"""
    content = f"""{BOLD}🗣️ "I'm not interested / I'm not looking to replace my roof."{RESET}

{BLUE}▶ ACKNOWLEDGE:{RESET}
"Totally understand — most homeowners aren't thinking about their roof unless there's a problem."

{BLUE}▶ ADDRESS:{RESET}
"The reason we're stopping by is because recent storms caused damage in this area, and 
many homeowners qualify through insurance without paying out of pocket. We're just offering 
a free inspection so you know where you stand."

{BLUE}▶ ASK:{RESET}
"Would you say your roof is at least 9 years of age or is it older?"""
    print_script_section("🚧 OBJECTION #1: NOT INTERESTED", content)

def show_objection_2():
    """Objection: Can't afford"""
    content = f"""{BOLD}💰 "I can't afford a new roof."{RESET}

{BLUE}▶ ACKNOWLEDGE:{RESET}
"I completely get that — a roof is a big expense."

{BLUE}▶ ADDRESS:{RESET}
"That's actually why most homeowners go through insurance. If there's storm damage, 
insurance typically covers the replacement, and you're only responsible for your deductible."

{BLUE}▶ ASK:{RESET}
"Would it make sense to at least check if insurance might cover it before ruling it out?"""
    print_script_section("🚧 OBJECTION #2: CAN'T AFFORD", content)

def show_objection_3():
    """Objection: Already have roofer / need to think"""
    content = f"""{BOLD}🤝 "I already have a roofer / I need to think about it."{RESET}

{BLUE}▶ ACKNOWLEDGE:{RESET}
"That makes sense — you definitely want to feel comfortable with who works on your home."

{BLUE}▶ ADDRESS:{RESET}
"What many homeowners do is get a second inspection just to make sure nothing was missed. 
Different contractors often find different levels of damage."

{BLUE}▶ ASK:{RESET}
"Would you be open to a second opinion so you can make the best decision?"""
    print_script_section("🚧 OBJECTION #3: ALREADY HAVE ROOFER / NEED TO THINK", content)

def show_full_script():
    """Show the entire script at once"""
    clear_screen()
    print_header()
    print(f"{BOLD}{CYAN}📜 FULL SCRIPT - ALL SECTIONS{RESET}\n")
    show_opening()
    show_free_inspection()
    show_scheduling()
    show_wrapup()
    print(f"\n{BOLD}{YELLOW}--- OBJECTION HANDLING ---{RESET}\n")
    show_objection_1()
    show_objection_2()
    show_objection_3()
    wait_for_enter()

def show_cheat_sheet():
    """Display a quick cheat sheet / summary"""
    clear_screen()
    print_header()
    print(f"{BOLD}{CYAN}📋 QUICK CHEAT SHEET (Memory Aid){RESET}\n")
    print(f"{BOLD}1. OPENING:{RESET} Ask about 9yrs old → damage check → " + 
          f"\"Free Courtesy Inspection\"\n")
    print(f"{BOLD}2. INSPECTION:{RESET} 30min, pics/videos, life expectancy\n")
    print(f"{BOLD}3. SCHEDULE:{RESET} Offer 2 days → AM/PM → 3 time slots → confirm name/address\n")
    print(f"{BOLD}4. WRAP:{RESET} No contract? HOA? Insurance or out-of-pocket? → insurance name\n")
    print(f"{BOLD}5. OBJECTIONS:{RESET}")
    print(f"   • Not interested → storms/insurance qualify, free inspection")
    print(f"   • Can't afford → insurance covers replacement, only deductible")
    print(f"   • Have roofer/need think → second opinion, different contractors find different damage\n")
    print(f"{BOLD}💡 KEY PHRASE:{RESET} \"Like the top of your home\"\n")
    wait_for_enter()

def interactive_menu():
    """Main interactive menu"""
    while True:
        clear_screen()
        print_header()
        
        # Main menu options
        print(f"{BOLD}{CYAN}🎯 SELECT A SCENARIO:{RESET}\n")
        print(f"  {GREEN}1.{RESET} 📞 Opening & Roof Age Check")
        print(f"  {GREEN}2.{RESET} 🛠️ Free Courtesy Inspection")
        print(f"  {GREEN}3.{RESET} 📅 Scheduling the Visit")
        print(f"  {GREEN}4.{RESET} ✅ Wrap-up & Insurance Questions")
        print(f"  {GREEN}5.{RESET} 🚧 Objection #1: 'Not interested'")
        print(f"  {GREEN}6.{RESET} 🚧 Objection #2: 'Can't afford'")
        print(f"  {GREEN}7.{RESET} 🚧 Objection #3: 'Already have roofer / Need to think'")
        print(f"  {GREEN}8.{RESET} 📜 Show Full Script (All sections)")
        print(f"  {GREEN}9.{RESET} ⚡ Quick Cheat Sheet")
        print(f"  {GREEN}0.{RESET} ❌ Exit")
        
        print(f"\n{YELLOW}{'─' * 55}{RESET}")
        choice = input(f"{BOLD}👉 Press number and Enter: {RESET}").strip()
        
        if choice == '1':
            clear_screen()
            print_header()
            show_opening()
            wait_for_enter()
        elif choice == '2':
            clear_screen()
            print_header()
            show_free_inspection()
            wait_for_enter()
        elif choice == '3':
            clear_screen()
            print_header()
            show_scheduling()
            wait_for_enter()
        elif choice == '4':
            clear_screen()
            print_header()
            show_wrapup()
            wait_for_enter()
        elif choice == '5':
            clear_screen()
            print_header()
            show_objection_1()
            wait_for_enter()
        elif choice == '6':
            clear_screen()
            print_header()
            show_objection_2()
            wait_for_enter()
        elif choice == '7':
            clear_screen()
            print_header()
            show_objection_3()
            wait_for_enter()
        elif choice == '8':
            show_full_script()
        elif choice == '9':
            show_cheat_sheet()
        elif choice == '0':
            print(f"\n{GREEN}👋 Thanks for using Texas Top Roofers Call Assistant! Have a great day!{RESET}\n")
            sys.exit(0)
        else:
            print(f"\n{RED}❌ Invalid option. Please press a number from 0 to 9.{RESET}")
            time.sleep(1.5)

def main():
    """Entry point"""
    try:
        interactive_menu()
    except KeyboardInterrupt:
        print(f"\n\n{YELLOW}👋 Exited. Good luck with your calls!{RESET}\n")
        sys.exit(0)

if __name__ == "__main__":
    main()
