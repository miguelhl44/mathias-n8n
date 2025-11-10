#!/usr/bin/env python3
"""
Test script for the MicroConnect Product Recommendation Chatbot
Usage: python3 test_chatbot.py
"""

import requests
import json
import sys
from datetime import datetime

# Configuration
WEBHOOK_URL = "https://your-n8n-instance.com/webhook/product-chat"
SESSION_ID = f"test-session-{datetime.now().strftime('%Y%m%d-%H%M%S')}"

def send_message(message):
    """Send a message to the chatbot and return the response"""
    try:
        response = requests.post(
            WEBHOOK_URL,
            json={
                "message": message,
                "session_id": SESSION_ID
            },
            timeout=30
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}

def print_response(response):
    """Pretty print the chatbot response"""
    print("\n" + "="*80)
    if "error" in response:
        print(f"❌ Error: {response['error']}")
    else:
        print(f"🤖 Bot Response:\n")
        print(response.get('response', 'No response received'))
    print("="*80 + "\n")

def run_test_suite():
    """Run a series of test queries"""

    print(f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║        MicroConnect Product Chatbot - Test Suite                            ║
╚══════════════════════════════════════════════════════════════════════════════╝

Session ID: {SESSION_ID}
Webhook URL: {WEBHOOK_URL}

""")

    # Update the URL prompt
    if "your-n8n-instance.com" in WEBHOOK_URL:
        print("⚠️  Please update WEBHOOK_URL in this script with your actual n8n webhook URL")
        print("   You can find it by clicking on the 'Webhook - Chat Message' node in n8n\n")

        url = input("Enter your webhook URL (or press Enter to skip): ").strip()
        if url:
            global WEBHOOK_URL
            WEBHOOK_URL = url
        else:
            print("Skipping tests. Please update the URL and run again.\n")
            return

    test_cases = [
        {
            "name": "Test 1: Specific HDMI Request",
            "message": "I need an HDMI cable for a MacBook Pro 2017 but it needs to have high quality output"
        },
        {
            "name": "Test 2: USB-C Cable with Length",
            "message": "I need a USB-C cable that's 2 meters long for data transfer"
        },
        {
            "name": "Test 3: General DisplayPort Query",
            "message": "What DisplayPort cables do you have for 4K monitors?"
        },
        {
            "name": "Test 4: Color Preference",
            "message": "I need a black HDMI cable, 3 meters"
        },
        {
            "name": "Test 5: Vague Request (tests clarification)",
            "message": "I need to connect my laptop to a monitor"
        }
    ]

    for i, test in enumerate(test_cases, 1):
        print(f"\n{'─'*80}")
        print(f"📝 {test['name']}")
        print(f"{'─'*80}")
        print(f"User: {test['message']}")

        response = send_message(test['message'])
        print_response(response)

        if i < len(test_cases):
            input("Press Enter to continue to next test...")

def interactive_mode():
    """Run in interactive mode for manual testing"""

    print(f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║        MicroConnect Product Chatbot - Interactive Mode                       ║
╚══════════════════════════════════════════════════════════════════════════════╝

Session ID: {SESSION_ID}

Type your messages below. Type 'quit' or 'exit' to stop.

""")

    # Update the URL prompt
    if "your-n8n-instance.com" in WEBHOOK_URL:
        print("⚠️  Please update WEBHOOK_URL in this script with your actual n8n webhook URL")
        url = input("Enter your webhook URL: ").strip()
        if not url:
            print("No URL provided. Exiting.\n")
            return
        global WEBHOOK_URL
        WEBHOOK_URL = url

    print("\n" + "="*80)
    print("Ready! Start chatting with the bot:\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Goodbye!\n")
                break

            if not user_input:
                continue

            response = send_message(user_input)
            print_response(response)

        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!\n")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")

def main():
    """Main entry point"""

    if len(sys.argv) > 1 and sys.argv[1] == '--interactive':
        interactive_mode()
    else:
        print("\nOptions:")
        print("  1. Run automated test suite")
        print("  2. Interactive mode (chat with the bot)")
        print("  3. Exit")

        choice = input("\nSelect option (1-3): ").strip()

        if choice == '1':
            run_test_suite()
        elif choice == '2':
            interactive_mode()
        else:
            print("Exiting.\n")

if __name__ == "__main__":
    main()
