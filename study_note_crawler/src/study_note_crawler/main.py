#!/usr/bin/env python
import sys
from study_note_crawler.crew import StudyNoteCrawlerCrew

def run():
    """
    Run the crew.
    """
    print("Welcome to the Zero-to-Hero Study Note Generator!")
    print("Please enter the URL you want to learn from:")

    # Check if URL is provided via command line args, otherwise ask
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        # In a real interactive environment, we use input().
        # But for automation/demonstration, we might defaults or handle empty input.
        try:
            url = input("URL: ")
        except EOFError:
             print("No input provided. Please provide a URL as a command line argument.")
             sys.exit(1)

    if not url:
        print("URL is required.")
        return

    inputs = {
        'url': url
    }

    print(f"Starting the crawler for: {url}...")

    try:
        StudyNoteCrawlerCrew().crew().kickoff(inputs=inputs)
        print("\n\n########################")
        print("## Study Notes Generated! ##")
        print("########################\n")
        print("Check 'study_notes.md' for your guide.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    run()
