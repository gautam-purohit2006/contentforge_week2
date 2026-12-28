"""ContentForge CLI application - SkillMe GenAI Internship Week 2."""
from dotenv import load_dotenv
from generator import ContentGenerator
from history import ContentHistory
from prompts import SYSTEM_PROMPT, caption_prompt, tweet_prompt, blog_outline_prompt

load_dotenv()


def print_header():
    print("\n" + "=" * 58)
    print("                 CONTENTFORGE")
    print("       Prompt-Powered Content Generator | Week 2")
    print("=" * 58)


def get_topic():
    topic = input("\nEnter your topic: ").strip()
    if not topic:
        print("Topic cannot be empty.")
        return None
    return topic


def display_output(title, output):
    print(f"\n{'-' * 58}\n{title}\n{'-' * 58}")
    print(output)
    print("-" * 58)


def main():
    print_header()
    generator = ContentGenerator(system_prompt=SYSTEM_PROMPT)
    history = ContentHistory()
    history.load()

    if history.entries:
        print(f"Loaded {len(history.entries)} previous generation(s) from history.json.")

    last_request = None

    while True:
        print("""
Choose an option:
1) Generate captions
2) Generate a tweet
3) Generate a blog outline
4) View history
5) Regenerate last request
6) Compare tweet prompting (without vs. with examples)
7) Quit
""")
        choice = input("Enter choice (1-7): ").strip()

        if choice == "1":
            topic = get_topic()
            if not topic:
                continue
            tone = input("Choose tone [professional/friendly/funny/inspiring] (default professional): ").strip().lower()
            tone = tone or "professional"
            prompt = caption_prompt(topic, tone)
            output = generator.generate(prompt)
            if output:
                display_output("GENERATED CAPTIONS", output)
                history.add("caption", topic, output)
                last_request = ("caption", topic, tone)

        elif choice == "2":
            topic = get_topic()
            if not topic:
                continue
            prompt = tweet_prompt(topic, use_examples=True)
            output = generator.generate(prompt)
            if output:
                display_output("GENERATED TWEET", output)
                history.add("tweet", topic, output)
                last_request = ("tweet", topic, None)

        elif choice == "3":
            topic = get_topic()
            if not topic:
                continue
            prompt = blog_outline_prompt(topic)
            output = generator.generate(prompt)
            if output:
                display_output("GENERATED BLOG OUTLINE", output)
                history.add("blog_outline", topic, output)
                last_request = ("blog_outline", topic, None)

        elif choice == "4":
            history.display()

        elif choice == "5":
            if not last_request:
                print("\nNo request to regenerate yet. Generate something first.")
                continue
            content_type, topic, tone = last_request
            adjustment = input("How should it change? (default: make it shorter): ").strip()
            adjustment = adjustment or "make it shorter while keeping the main meaning"
            if content_type == "caption":
                prompt = caption_prompt(topic, tone or "professional", extra_instruction=adjustment)
            elif content_type == "tweet":
                prompt = tweet_prompt(topic, use_examples=True, extra_instruction=adjustment)
            else:
                prompt = blog_outline_prompt(topic, extra_instruction=adjustment)
            output = generator.generate(prompt)
            if output:
                display_output("REGENERATED CONTENT", output)
                history.add(content_type, topic, output)
                print("Regenerated content saved to history.")

        elif choice == "6":
            topic = get_topic()
            if not topic:
                continue
            print("\nGenerating a tweet WITHOUT few-shot examples...")
            without_examples = generator.generate(tweet_prompt(topic, use_examples=False))
            print("\nGenerating a tweet WITH few-shot examples...")
            with_examples = generator.generate(tweet_prompt(topic, use_examples=True))
            if without_examples:
                display_output("WITHOUT FEW-SHOT EXAMPLES", without_examples)
                history.add("tweet_zero_shot", topic, without_examples)
            if with_examples:
                display_output("WITH FEW-SHOT EXAMPLES", with_examples)
                history.add("tweet_few_shot", topic, with_examples)
            if without_examples or with_examples:
                last_request = ("tweet", topic, None)

        elif choice == "7":
            history.save()
            print("\nHistory saved. Thank you for using ContentForge!")
            break

        else:
            print("\nInvalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted. Run again to continue using ContentForge.")
